# Q8. Moving a sparse correction between a row and a common pad

19 December 2026. **Author reduction; publication step open.** See
[plan](plan.md) for the comparison-B goal and the prior worktree. This is
a different sufficient route for the shallow scalar subproblem of I1.
It does not use D12's implication or any of its post-experiment claims.
It bypasses both the large-modulus errors and the weak parity code of Q7.
The useful point is that one can change the pad while retaining a
*correlated sparse correction list*, before publishing the chosen row.
The list's positions are not the positions of the primitive's errors.

## 1. Parameters and independent premise

Use XOR throughout this note. Let N=2^n, n/4 <= h <= n, a=floor(h/2),
b=h-a, I=2^a, J=2^b. Inputs are a row i and a column j. The private
description computes the Boolean table f on h bits at fan-in two depth
D=o(n), with a public bound and a common padded topology (see Section 4).
The contract concerns equal functions, not uniform words. All tables
can be computed by the compiler in poly(N) time.

Put r=floor(b/32), k=2^(8r), alpha=k^(-1/2), and
p=2^(-r)=k^(-1/8), for r>=4. Write

    t = 2 p (1-p).

Use one ordinary binary decisional LPN comparison, in the notation of
[Low Noise LPN, Definition 1(3), p. 6](https://eprint.iacr.org/2015/013.pdf#page=6).
Explicitly the premise bounds the acceptance gap eps(S) of nonuniform
tests of size S on

    (W, W theta + Z)   versus   (W, U),

where W is uniform J by k, theta uniform k bits, Z independent bits of
rate alpha, U uniform J bits, with independent choices. We would use
negligible eps at every polynomial in k, including the displayed sample
count (J < 2^32 k^4). This is an explicit nonuniform premise. No
theorem transferring security from another error law, auxiliary input
hypothesis, pairing, or implication between assumptions is invoked.

## 2. A joint pad switch

Let E,D0 be independent J-bit vectors with independent rate-p bits.
Write F=E+D0. For any fixed J-vector g,

    (W, V=g+W theta+E, F)
    (W, V=U,            F)                                          (8.1)

have test gap at most eps(S), even if F is supplied in full. In the
second line F has independent rate-t bits, independent of W and U.
All public deterministic processing, including an arbitrary nonlinear
algorithm taking F as input, is allowed at its full cost. The statement
is unconditional as an inequality in eps.

Indeed, conditional on F the bits of E are independent with probabilities

    P(E_j=1 | F_j=0) = p^2 / (p^2+(1-p)^2) = u,
    P(E_j=1 | F_j=1) = 1/2.

Here alpha <= p^2 <= u <= 1/2. For each of these conditional
probabilities v, XOR a Bernoulli(alpha) bit with an independent bit of
probability (v-alpha)/(1-2 alpha). This realizes v. Thus draw F first,
then this vector of additional bits B conditional on F, and add g+B
to the second part of the ordinary challenge. This is exactly (8.1).
For nonuniform tests fix F and B by averaging the signed gaps, so no
real-valued sampling oracle, rounding argument or independence of a
test chosen after F is necessary. For auxiliary variables fixed before
W and the errors the same argument applies conditionally. Crucially
neither E nor theta nor D0 is needed by this first change.

More generally F can be any joint side variable independent of the
matrix and secret for which E conditional on F is a mixture of
translations of the same independent rate-alpha noise. The statement
charges no multiplicative enumeration of the possible lists. It is not
a rule allowing arbitrary disclosure of sparse noise locations.

## 3. Exact relation remaining at the publication step

Use W,V once per table. For each of the I rows the following two
descriptions can be passed to a prospective publication algorithm:

    ordinary:   (g, F)       with value g(j) + F_j;
    alternate:  (theta, D0)  with value V_j + W[j,:] theta + D0_j.

Here g is a short row circuit, with its row index already specialized.
The honest compiler uses ordinary rows only. Draw W,V uniformly, and
draw every ordinary F independently at rate t (XOR of two rate-p
draws). All these choices use bounded fair tapes. On a programmed pad
in the first line of (8.1), these two row values are **identical**
everywhere. In particular no approximate equality, correction modulo
carries or computational comparison is needed to verify the identity.

The remaining construction task is a randomized algorithm P that
prints a whole five-state program for these tables. It may have a
fixed failure branch independent of the desired bit values. Require:

1. On honest all-ordinary tables it computes the perturbed table with
   simultaneous failure probability at most eta, including all caps.
   The length of each candidate is at most 2^((1-xi)h) for a fixed
   xi>0. All modes use poly(N) bounded work and randomness.
2. On the first line of (8.1), compare the complete output using the
   ordinary selected row (g,E+D0) with the output using (theta,D0).
   Keep every other row ordinary with its fixed description and fresh
   independent correction. The averaged gap at the required size
   should be bounded by beta. The observer may have both original
   short descriptions as well as W,V, but need not be given the
   individual corrections. The algorithm in alternate mode may not
   need g or E for that row. The comparison must be *proved* for an
   algorithm, not adopted as a hardness assumption.

These are sufficient conditions, not claims about an existing P.
In particular making F public in the final alternate comparison does
not follow from (8.1). We give a wide consistency example below.

Suppose two tables agree. Change one row from its first spellings to
its second. Start with the first ordinary spelling, replace the pad
using (8.1), then change to alternate mode. Here is the full midpoint
sampler for this row: compute its common truth vector g by enumeration,
draw W,theta,E,D0 and assign V=g+W theta+E, run P with the alternate
description and the remaining ordinary rows. Nothing at the midpoint
depends on which spelling produced g. Reverse on the second side.
The one-table gap is thus at most

    2 I (eps(S)+beta).

The first hybrid knows all ordinary descriptors and F and hence can
regenerate the whole publication, even if P processes unrelated rows
jointly. At the second hybrid we require only the averaged comparison
in item 2, not an experiment in which the observer is given W theta,
E or the coins of P. One can choose S for each invocation to cover
the final observer, all descriptions, all remaining random tapes,
the full pad computation, the call to P and all later processing,
using the quadratic multitape simulation convention of prior I2.
All these sizes are poly(N), hence poly(k), at these fixed ratios.
The proof changes one independently sampled table at a time; it does
not reuse a pad across fresh tables.

## 4. Correcting the observable bit errors

Make R=2n+1 complete independent publications and take the majority
bit at each address. For a fixed cell, a majority of flips has
probability at most 2^R t^((R+1)/2). This uses a union bound over
subsets of that size. The probability of any incorrect cell or bad
base publication is at most

    eta_final = R eta + I J 2^R t^((R+1)/2).                        (8.2)

The second term is 2^(-Omega(n^2)). No independence across columns
of failed *programs* is assumed. The indicators being bounded are
the honest raw flips, whether or not a program delivers them.

Programs read a single input bit or a constant per instruction, with
even permutations of five states, rightmost acting first. Verify
the required outputs on the whole group action (identity or the fixed
5-cycle on all five states). For malformed but syntactically valid
products one can first apply the fixed finite group test of Q7 section
4 for equality to that cycle. A binary carry-save tree followed by
a carry-lookahead sum and threshold test gives a depth O(log(R+2))
AND/NOT circuit for majority. Compile it above the R lists by the
commutator and negation rules of the prior query-v1 section 4:
two true cycles renamed to (01234),(02431) give commutator (03241);
either identity gives identity. Renaming is applied to whole lists.
Thus the extra length factor is poly(n).

On any failure of the full-table verification substitute a direct
program for the original circuit. Unfolding the circuit and applying
the same rules costs 2^O(D) poly(n), including the use of a common
topology by truth-table and input selectors of depth O(D+log n).
Pad by identities to fixed length 2^floor((1-xi/2)h), eventually,
taking 0<xi<1. Use a public small-n table branch before this fits.
All tapes are then correct. For q0 fresh scalar outputs the gap is

    q0 [ 2 R I (eps(S)+beta) + 2 eta_final ].                       (8.3)

The test sees both circuits and every instruction. In the proof first
charge the fallback on each honest endpoint, then compare the unchecked
lists. The powers in (8.3) cost no superpolynomial factor in k. The
subsequent integration into the NCT compiler is a separate obligation.

## 5. Storage and a boundary

Use blocks of length B=2^r in the column index. A list of n^2 slots
per block suffices, with a flag and an r-bit offset per slot. The
expected number in a block is at most 2 under either correction law.
For an integer s=n^2 the probability of at least s entries is at most
2^s/s! by a union bound on s-subsets, zero when s>B. Since
s! >= (s/2)^floor(s/2), even after I J blocks the error is negligible
in N. All operations on a full correction before capping can use the
full J bits at the compiler. If using a dummy on an overflow, apply
that rule on both sides of each affected comparison or add its
probability. Do not silently condition the pad comparison on success.

The ordinary correction **alone** has cost at most
poly(n) I J / B bits. A five-state lookup for the membership flag of
each slot uses a truth table of arity h-r for each stored bit followed
by comparisons with the low r input bits, and a balanced Boolean OR
over n^2 slots. The length is poly(n) 2^(h-r). This counts the input to
P, and shows why correcting a sparse vector is affordable if one can
protect that computation. Printing those slots in the clear is not a
proof of item 2. W and V cost J(k+1) bits, and direct storage of all
alternate secrets costs I k bits. The alternate dot product alone
can use linear-cost parity of k two-input ANDs on table entries of
arity at most max(a,b): the whole-product parity trick is to replace
the true cycle by a fixed involution via constant-size tests on A5,
concatenate, and convert the result back. The tests and conversion
are those of Q7 section 4. None of these separate costs proves the
bound for a private combination.

A wide P may simply materialize the noisy table and print one
conditional cycle per true assignment in fixed lexicographic order
with fixed padding. This has beta=eta=0 because the two programmed
tables coincide. It costs O(2^h poly(n)), outside the required bound.
At a zero or constant row the same identity and flip estimates apply.
For p=0 the pad change of section 2 is not justified for positive
alpha, even though no correction is needed. This is deliberately not
a claim of a working short sampler.
