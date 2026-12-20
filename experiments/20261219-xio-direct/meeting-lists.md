# Q39. Short meeting instructions instead of a common normal form

20 December 2026. **Author reduction; missing family of lists.**
A direct application of [Q38](rescale.md) to [December B](plan.md)
that requires neither a scalar compiler nor the array and shuffle
premises. No claim that every short program has the property below.

## 1. A direct criterion

Fix the polynomial bound s(n), N=2^n, a rational 0<epsilon<1
and a public bound B=2^floor((1-epsilon)n) eventually. States
can simply be positive NOT, CNOT and two-control Toffoli words
on n wires of length <=B (distinct wires inside a gate, rightmost
acts first). A state may instead include private metadata of
poly(N) bits. Its projection to a word must be deterministic.
For each endpoint P there must be a set F(P) of permitted states:

* Every given word of length <=s(n) can be initialized deterministically
  into F(P) for its own endpoint, and every state in F(P) projects to
  the same P. No test for membership in all of F(P) is needed.
* From any state x in F(P) and **any** b-bit string j, b<=C n
  for a fixed integer C>0, a common deterministic algorithm A
  returns a state A(x,j) in F(P). Pad the instruction length to
  C n (including padding a variable menu with stay-put replies).
  Initialization, projection, A, and checking the resulting word
  if needed all have bounded poly(N,s) cost.
* For every x,y in F(P) there exist instructions j,k with

      A(x,j) = A(y,k).                                             (39.1)

  This is equality of **entire states**, not just of their
  projected permutations. The instructions can be unrelated.
  They need not be found given x alone; even the common state
  need not be canonical among all descriptions of P.

**Conclusion.** Repeatedly replace the current state by the
result of one independent uniform instruction. Use N^(C+1)
rounds. For a fixed pair couple the instructions by any bijection
sending a witnessing j to k. The chance of meeting is at least
N^(-C), not N^(-2C); after meeting use identical coins. Induction
shows that the probability of still differing is <=exp(-N).
Only the last word is released. Project, then pad deterministically
with NOT pairs and the five-letter identity in [Q32](fixed-subcubes.md)
to B+6. This is exact on every tape and input and costs poly(N,s).
Use the maximum with s(n)+6 outside the eventual range and Q32's
fixed finite conventions (length parity exception at one wire).
The bound is on full words, with both originals known. A polynomial
number of fresh outputs gains its multiplicative factor only.
The argument uses no security assumption. Distribution of the
last word within the permutation fiber need not be uniform.

It suffices that the two lists of distinct possible successor
states intersect. In particular no random walk conductance bound,
triple intersection, or center common to all lists is necessary.
Using the lists {a,b},{b,c},{a,c} for three states illustrates
the distinction. If every list member is allowed as a state then
membership of the original input in the intersection is not
required. F(P) can be the closure under the list procedure of
the original inputs for P; it is **not** enough to check (39.1)
on the original inputs and ignore this closure.

## 2. Bounded paths and different procedures

Instead of (39.1) allow each of two paths to a common state
to use a *sequence* of instructions. It suffices to be able to
decode each whole path deterministically from <=C n bits, reach
its endpoint in poly(N) bounded work, and totalize invalid strings
within F(P). This follows by taking the path decoder as A. For
example a polynomial in n number of choices per step allows
O(n/log(n+2)) choices in succession, or a deterministic long
segment between each two choices. A plain path length of poly(N)
with that many unrelated choices does not imply this statement.
In particular [Q35](local-matrix.md) alone gives no such decoder.

A further useful case is a menu of poly(N) deterministic updates,
not necessarily using the same reasoning. For every equivalent
pair some update, possibly selected differently on the two
sides, should take it to the same full state. The menu index costs
O(n) bits. It can include e.g. all choices of a **constant** number
of wire subsets. Irrelevant entries may just keep the state.
One may verify a new word's function on all N inputs, check
syntax and the length cap, and otherwise retain the old word;
if metadata is used, closure still has to hold. A procedure that
always verifies the endpoint but is not reusable on its own
outputs is not established by this observation.

## 3. Randomized commands

Allow A to use additional fresh randomness on each call.
Replace (39.1) by the following construction objective: for every
equivalent pair of states there is a pair j,k whose two whole
successor laws have gap <=1-N^(-a) against all nonuniform
poly(N)-size tests, for a fixed positive integer a, at the budgets
in Q38. The other menu entries still preserve the state class
and endpoint on every tape. This is **not a new premise**.
For a fixed test, match j,k by the bijection above and bound
the difference of the two uniform mixtures by

    1 - N^(-C-a).

Indeed one pair of terms obeys the improved bound and each other
pair contributes at most one before averaging. A pair j,k chosen
for the particular test and size is enough if the same inequality
is obtained uniformly. Now [Q38 Section 4](rescale.md) applies
with N^(C+a+1) calls. This argument uses neither an efficient
method to choose j,k nor a statistical coupling of the special
pair of output laws.

## 4. Quantifiers at a subexponential scalar size

For the alternative scalar application, combine Q38 with
[the review of Q36, Section 7](binary-route/weighted.md). Even
without a known growth rate it suffices to have a single update
acting on five-state programs with common input lengths of
logarithm o(n) and always giving common public output lengths
of logarithm o(n), uniformly on **each sequence** of such input
sizes. Require bounded poly(N) time with one common exponent
and an inverse-polynomial upper bound on the gap **on the
whole pair**, uniformly at the Q38 nonuniform sizes. This is
a stronger comparison than meeting with merely inverse-polynomial
probability. The latter is not sufficient with an unknown number
of useful rebuild rounds.

Perform n updates under public work, length and tape caps as in
the review. Keep the last valid program on exceeding any cap
or failing direct verification. Use cap 2^floor(h/2) for the
length and pad only at the end. Any fixed number t of first
updates obeys the required common bounds eventually by finite
induction. For each desired test power k choose t large enough
that the t-fold product of the comparison bounds is <=N^(-k-1).
Use the remaining guarded updates as part of the final test D
in Q38. Those updates depend only on the last program and common
public data; they do not have access to the initial spelling.
They cost poly(N), whether or not they are in the useful size
range. Thus the same proof gives a negligible final gap. The
algorithm does not depend on t or k.

**Unresolved.** There is no list or menu here with the required
meeting guarantee on every unrestricted equivalent pair and the
whole closure. This isolates an alternative target with O(n)
bits of pair-dependent choices and no downstream dependencies
for Sections 1-3. It does not relax the final output length,
exactness, absence of extra wires or repeated-call requirements.
