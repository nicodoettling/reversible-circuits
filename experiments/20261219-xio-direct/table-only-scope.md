# Why the main compiler should use the supplied spelling

21 December, 146675c with direct drafts. [Contract](plan.md).
The user's question is an obstruction to table-only reconstruction,
not a request to base the compiler on a new one-wayness hypothesis.

**Conditional observation.** Suppose a family of Boolean functions
f_k on n-3 bits with polynomial-size, logarithmic-depth bounded
fan-in evaluation after fixing the key has the following PRF
guarantee: its complete table under a random key is indistinguishable
from a uniform Boolean table to poly(N)-size tests, N=2^n, with
negligible-in-N gap. This is a black-box premise for the observation
only, not a proposed dependency of the compiler. If using a usual
key parameter lambda one needs input length and security covering
the whole table and poly(N) work, for example lambda=n^c and a
security bound 2^(lambda^d) with cd>1 and correspondingly small
gap. Ordinary polynomial security in lambda does not suffice.

For a fixed triple cycle C on three bits, define

    P_f(x,z) = (x,C^f(x)(z)).

For f=f_k these are promised permutations at some fixed polynomial
source bound. Indeed convert the evaluation to AND/NOT depth
O(log n). On each gate implement a designated conditional triple
on the three local bits. A literal uses controlled swaps along
bit paths with a spare context wire restored, constants use
uncontrolled swaps, and NOT uses an unconditional triple times
the inverse of the conditional one. For AND commute triples
(a b c) and (a d e) sharing just a; the result with commutator
A B A^-1 B^-1 is (a b d) if both are enabled and identity
otherwise. Thus any requested triple works by choosing the five
labels. Four copies per level still cost poly(n). The swap of
neighbors uses mixed controls, with negations surrounded by NOT
pairs and spare-wire recursion as in Q211 Section 4. No local
initialization is assumed.

Given the table alone, the probability of producing **any** correct
n-wire positive word of length <=L=O(N^(1-epsilon)), epsilon>0
fixed, in poly(N) time under this distribution is negligible.
In fact the success event can be checked on the complete table,
so the PRF guarantee transfers its probability from a uniform f.
The latter probability is bounded by

    (1+n+n(n-1)+n binom(n-1,2))^L / 2^(N/8).

Round L up and allow internal blanks for shorter words. Distinct
f give distinct tables, and L log n=o(N). A capped promise algorithm
is enough; no behavior is required off the promise. This positive
one-wayness implication is the elementary counting principle behind
the circuit-compression barrier. It is not a claim about a
uniformly sampled raw gate list. It does not need the successful
word to encode the key or to remain in the sampled subclass.

**Consequence for the project.** A generic table-only reconstruction
theorem would contradict this premise. Even probabilistic success
inverse polynomial in N would suffice. An OWF limited to recovering
an encoded key need not have this consequence; the accepted output
relation is wider. Moreover a poly(n)-bit circuit to an n 2^n-bit
table is not polynomial time in the unpadded description length.
Low depth of an OWF alone is not the stated PRF premise.

Comparison B supplies a short spelling to the compiler, including
on every fresh call. This argument does not supply that input from
a table and does not exclude even statistical comparison using
the spelling. Prioritize a construction retaining that information
while proving comparison of the printed words. Keep the table-only
results as conditional reductions and special cases, not a reason
to expect an unconditional general reconstruction algorithm.
