# Q111. Two unranked answers suffice

20 December 2026. **Author proof of a general transfer. Missing list
generator.** [December B](plan.md), [Q108](exact-probes.md),
[Q110](sorted-mixture.md). Unlike the plurality route there need
not be any advantage at all over the other answer. The correct
choice may vary arbitrarily with the input. We use the candidate
algorithm on related **equivalent pairs** of short reversible words,
not an oracle for choosing the correct answer.

## 1. Sufficient task

Use N=2^n, positive NOT/CNOT/Toffoli words (distinct wires, rightmost
acts first). Fix any polynomial input bound s(n). Work also at the
single enlarged bound s'(n)=2s(n)+100(n+1)^2. Fix 0<alpha<=1/4
rational at this enlarged bound. Write e=floor(N^(1-alpha)).
Seek a bounded poly(N,s') algorithm given a source for any
permutation F under s' returning a pair A,B of literal positive
permutation words on n wires, each of length <=e, such that

    F(x) in S_x={A(x), B(x)}    except on <=e inputs x.           (111.1)

Allow duplicate answers, unknown misses, and success probability
>=N^(-C) for fixed positive integer C. Check (111.1) using the
table; use a fixed blank on failure. Require negligible-in-N gap
on the entire returned pair or blank, uniformly on equivalent inputs
including unequal lengths, given both descriptions, at all nonuniform
poly(N) test sizes. A deterministic table-only generator is sufficient
and gives identical final words if it always succeeds. The task
can instead use unordered lists by sorting the two descriptions.
No repeated public setup. This is a task, not a new assumption.

**Conclusion if supplied.** A bounded poly(N,s) exact compiler
for the original sources, with eventual common length
2^floor((1-alpha/10000000)n) on the same wires. Complete-word
gap negligible in N, also for poly(N) fresh calls with both
inputs known. No assumption on cycle sizes, agreement of the two
candidates, tie frequencies or preferred candidate.

## 2. Block and shear choices

First obtain A,B for P, the actual source permutation. All choices
below, except invoking the generator, use only these two published
words, later published words and the common table. Set

    r=floor(alpha n/128), J=2^r, H=N/J.

Use a linear chart sigma writing x as (t,i), with r low bits i
specifying a slot of one of H blocks indexed by t. Identify
points with their labels when convenient. Our reference answer
at x is y=A(x), with possible other preimage x'=B^(-1)(y).
Choose sigma so that at most N/J records with x'!=x have the
same slot as x'. Indeed select r independent linear forms one
at a time. On every nonzero surviving difference, a uniform
linear form outside the previous span separates with probability
at least 1/2, since the excluded forms all vanish there. Scan
all N forms taking the best with fixed ties and complete to
a basis. This uses no input-dependent source syntax.

With an (n-r)-by-r binary matrix L, for each ordered pair of
slots i,j define the affine permutation in these coordinates

    tau_ij(t0,i0) = (t0 + L(i0+i), i0+i+j).                       (111.2)

It sends x=(t,i) to z=(t,j). Across the variables of x the map
is still a full permutation; i,j are parameters, not read from
the moving input inside (111.2). All arithmetic on labels is
binary. Use sigma and its inverse to act on original points.
Each tau and its inverse cost <=100(n+1)^2 gates even in original
coordinates by affine elimination.

For x' of different slot the block of z'=tau_ij(x') is uniform
under uniform L. For fixed z, at most two other z' can have
S_z intersecting S_z': only A^(-1)B(z) or B^(-1)A(z) can do so,
by bijectivity. The two z,z' are distinct here. Hence the expected
number of (x,j) with different original slots but intersecting
sets is <=2 N J/H=2 J^2. Choose a single L meeting this bound
by conditional expectation: each possible coincidence with a
specified other z' is a linear test on the entries, discarding
duplicate targets and incompatible slots. Exact counting uses
elimination. Thus except on a list of at most

    N/J + 2 J^2                                                   (111.3)

x with x'!=x, S_z and S_z' are disjoint **for every j**. The
algorithm need not print that list.

## 3. Either a reference or a direct decision

For each i,j obtain C_ij,D_ij satisfying (111.1) for

    P tau_ij P^(-1).

These inputs are legitimate words of length <=s', by reversal,
concatenation and the affine construction. They have short
descriptions even when A,B are long: A,B are **not** used to
spell P. The same choice of tau can be used with either original
spelling. Define the two readings at x=(t,i) for the target z=(t,j):

    c=C_ij(A(x)),       d0=D_ij(A(x)).

Count how many of the two readings belong to S_z, **with**
multiplicity, so two equal hits count twice. The desired decision
at any target z is just a Boolean choice between A(z) and B(z).

* Try every slot i as a reference in the block t. Require exactly
  one hit for every j. Select A(z) if that hit is A(z), B(z)
  otherwise. Check the resulting answers on **all** slots against
  the true table. Store the first successful reference i if any.
* If none succeeds, mark the block direct. On a query x in that
  block, as source slot i, return A(x) if for some j **both**
  readings belong to S_z. Otherwise return B(x).

There is one stored choice per block, not one per slot. Verification
of a proposed reference is table-only, not an instruction to print
a table of the answers.

**Proof.** The stored-reference blocks are exact. In a direct
block consider first an x with P(x)=A(x). For every j for which
the composite list succeeds at A(x), one reading is P(z). If the
base list covers all these z and all composite calls succeed
there, at least one hit occurs for every j. If every count were
one, the slot i would pass the whole reference test. Therefore
a double hit exists and the direct decision is correct.

Now suppose P(x)!=A(x) and P(x)=B(x). If the base list covers
the true preimage of A(x), that preimage must be x'=B^(-1)A(x):
the other possible preimage x is impossible. In particular x'!=x.
Whenever the composite list succeeds at A(x), one reading is
P(tau_ij(x')). Outside (111.3), if the base list covers this
point's input z', that reading is outside S_z. Thus no j gives
a double hit and the direct decision is correct. If A(x)=B(x),
a covered x needs no decision.

The number of errors of the resulting selector is at most

    E0 = (2+3 J^2)e + N/J + 2 J^2.                               (111.4)

Indeed the base misses at x and P^(-1)A(x) each cost <=e.
For each fixed i,j the maps x -> tau_ij(x), tau_ij(B^(-1)A(x))
and A(x) are permutations, even though we use only x in slot i.
Hence the two base misses at z,z' and the composite miss at A(x)
cost <=3e per i,j. No independence of failures, averaging over
input circuits, or large relative cycles was used.

Two boundary examples help explain the decision. For exact data,
if the composite guesses coincide with the true image twice, a
correct A reference is detected by the double hit. If instead
the guesses always split between the two possible targets, a
correct A reference gives *one* hit per slot and the entire block
can share that reference. A falsely placed reference that happens
to work is equally acceptable.

## 4. Paying once for the block choices

We need the decision as a triple on a physical local register
when the original query is any affine injection of the remaining
context into n bits. This is precisely the comparison input
needed for sorting in [Q110 Section 2](sorted-mixture.md).
Constants such as fixed slot labels and temporary pins are part
of the injection. Use [Q108](exact-probes.md) with eta=alpha/16.

For each fixed i,j the readings for the direct case are bits of
C_ij A and D_ij A evaluated on the query x. To compare to S_z use
A tau_ij and B tau_ij at x, gating the result on slot i.
For the reference case the query is z=(t,j). Evaluate C_ij A
tau_ij^(-1) and D_ij A tau_ij^(-1) there, and compare to A(z),B(z).
Gate on slot j. Thus all bit tests are probes of **permutations**
of length O(e+poly(n)); no witness-dependent address selection
or clean register is implicit. Equality of n-bit strings and local
decisions have O(log n) depth above these probes.

Make the direct answer by OR over <=J^2 tests, each testing slot
i and a double hit. For any one fixed reference i use OR over
<=J tests to return the decision for the actual target slot j,
on the reference promise. Defaults on other blocks may be arbitrary.
A balanced OR over J^2 bits costs O(J^4) copies by complementing
a balanced AND once at the two ends. A loose bound on **all**
such provisional decisions is

    poly(n) J^5 2^(alpha n/16) (e+1).

It remains to select among these decisions. For each of the J+1
modes including direct, print its membership predicate on block t
as the XOR of equalities to the block labels assigned that mode.
An equality to t is a test of affine bits of the original query.
Thus across **all** modes the total charge is poly(n)(H+J):
each block occurs once. AND each membership with the corresponding
provisional decision, then XOR across modes. Long XOR is linear
in total price via conditional double swaps, not a balanced tree
of repeatedly expanded ANDs. These last ANDs cost only a constant
factor. We obtain a conditional triple for the complete decision
at cost

    B0 <= poly(n)(N/J + J + J^5 2^(alpha n/16)(e+1))
       <= poly(n) N/2^r.                                        (111.5)

It is important that the decision for a reference is assembled
**before** testing membership. Substituting full tables inside
the OR over target slots would not justify (111.5).

## 5. Whole permutation and comparison

Apply the sorting and conjugation argument of [Q110 Sections
2-3](sorted-mixture.md) with just the two candidates and slack
alpha'=alpha/512. We check the interface rather than assuming
a small fan-in depth for the block table. Both lengths fit
N^(1-alpha'); (111.4) is <=N^(1-alpha'/100) eventually.
A comparison of two original slots in a sorting bin uses two
specialized decisions from Section 4, then constant Boolean
overhead for the order and ties. Thus it costs O(B0) up to
polynomial factors. At sorting width floor(alpha' n/16) the
endpoint cost with its fifth-power overhead is at most
poly(n) N 2^(-r+5 alpha' n/16), better than Q110's required
N^(1-alpha'/3) up to polynomial factors. All subsequent steps
of Q110 use only this literal sort, A,B and the complete table:
keep constant-choice blocks, conjugate the low flips, repair
the even residuals and use the deterministic [Q24 Section 2](
orbit-copies.md) assembly. This gives prepadding length at most
poly(n) N/2^floor(floor(alpha' n/128)/100), fitting Section 1
with slack. Use the verification, padding and finite conventions
of Q109 Section 5, including the one-wire parity exception.
All work is bounded poly(N,s) for fixed parameters.

For each of 1+J^2 list positions allow ceil(16 n^2 N^C)
independent attempts with a fixed blank on failure, keeping the
first success. If exhausted abort to a dummy in the comparison
and to the padded original in the real compiler. The honest
exhaustion probability is negligible by the union bound. The
first list is used in choosing the shears, so one must not
compare composite calls selected differently in the two worlds.
Instead replace the preallocated attempts one at a time. At each
replacement fix a common earlier history: sigma, L and the
required affine word at a composite position are fixed. The two
challenge source words compute the **same** permutation at that
position and are within s'. A nonuniform test may hardwire both
original descriptions and the history and perform all subsequent
common and mixed computation with the challenged data. A position
not reached has zero cost. The enlarged size is polynomial in N.
Thus the gap before fallback is at most

    (1+J^2) ceil(16 n^2 N^C) times the one-attempt gap.

Charge both honest exhaustion probabilities, then multiply by the
number of fresh final words, enlarging the size for the other calls.
All verification and correction data come from the table and
compared outcomes. The final circuit is exact on every tape.

**Open step.** Produce comparable *pairs* satisfying (111.1) for
all short sources. The transfer removes the advantage condition,
not the need to cover nearly all inputs or compare the full lists.
A pair containing the supplied spelling for all x has trivial
utility but does not establish that comparison. The requirement
is for one algorithm applicable at s', not for agreeing candidates
under multiple adaptive queries or any oracle assumption.
