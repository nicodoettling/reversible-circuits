# Learning from failed spellings: checkpoint

21 December 2026 on 146675c with the experiment delta.
Original [contract](../plan.md). **Unconditional algorithm
and certificate alternative. No universal success claimed.**

Use the letters of a proposed spelling as variables. For
g(w) the exact number of endpoint errors, learn a tensor
diagram for 1/g **only on failures**. A candidate h can
be challenged by finding a nonzero coefficient of
g^2 h-g. A counterexample is necessarily a failure, so
gives a legitimate new numerical sample. If the identity
holds everywhere, 1-g h is the exact success indicator
and a nonzero entry produces a genuine spelling. The
promise gives nonemptiness without a given positive word.

The [proof](failure-diagram.md) also uses local Boolean
verifier equations to find an acceptable priced response
instead of the exact endpoint. Learn by interpolation on
actual substitutions of letters and their complementary
contexts. Nonsingular minors consist entirely of failed
tests. Failures at a proposed slot grouping can therefore
be used to choose **another grouping**, by an explicit
parse search over sets of slots. These are tensor
factorizations of verification functions, not matched
subcube trees describing a permutation.

The missing bound is on the certificates encountered on
general short endpoints, or a method to use them even
when large. No empirical or cryptographic premise.

**Second step.** [Moving diagrams](moving-diagrams.md)
removes the common hierarchy requirement, even between
consecutive states of the same verifier. A transition
reads one slot, not necessarily a new slot. Its output
is a sum of old diagrams with single-leaf multipliers.
Compare this sum to a completely new diagram as a formal
multilinear polynomial. A nonzero evaluation can be
converted to an actual word by fixing one letter at a
time. Thus even a single successful word suffices at
the last transition, without fitting its indicator.

**Direct price milestone.** [Signed powers](signed-powers.md)
needs just one pool and allows either global sign. Square
the normalized signed price of an actual full-depth word,
rebuilding on a new tree after each nonfinal square.
Degree O(1+s log(n+1)/n) suffices even for a single
promised witness, so only logarithmically many intermediate
scalars need charts. On unresolved rounds the certificate
is specific to one power, wholly on below-threshold words.
Controlling these intermediate ranks remains open.
