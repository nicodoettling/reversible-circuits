# Q41. A single strict shortening on two geodesic flanks suffices

20 December 2026. **Author reduction; missing general local rule.**
Direct [comparison B](plan.md), without additional assumptions. This is
a different use of the input spelling from [Q39](meeting-lists.md).
Nothing about the intermediate outputs has to be statistically stable.
Only the last word will be given out. No sampler on uniform words or
obfuscator for arbitrary circuits is invoked.

## 1. Which words require a lemma?

Use the original positive alphabet G of NOTs, CNOTs and two-control
Toffolis on distinct wires (one order of the controls), in a fixed
public total order. Products act rightmost first. Fix the given
polynomial s=s(n), N=2^n. Call a word geodesic if no shorter word
has its permutation. This concerns printed letters, not depth or the
time of synthesis. Call a word u critical if it is not geodesic but
its prefix and suffix of length |u|-1 are both geodesic. Equivalently
**all** its proper contiguous subwords are geodesic: a shorter
replacement inside a geodesic would shorten it.

Here is a sufficient local construction problem. For every critical
u of length at most s+1, on input just u, print **any** strictly
shorter positive word for its product. Use bounded poly(N,s)
work, also on other words. No need to recognize the promise.
It is enough if the success probability on each promised input is
at least N^(-c) for a fixed positive integer c. Outside success an
arbitrary answer is fine: check length, syntax and the entire
permutation before using it. There must be a uniform procedure;
this is a proof obligation, not a new hardness assumption.

**Claim.** Such a procedure gives the full comparison with arbitrary
fixed positive exponent saving below one, including unequal lengths.
There is no requirement about optimal spellings occurring in the
local search. In fact if d is the minimum length of u's product and
m=|u|, then

    m-2 <= d <= m-1.                                              (41.1)

Deleting the first letter leaves a geodesic of length m-1; prepending
the deleted letter to a shortest spelling of the whole product also
realizes that suffix since the gate is involutory. This proves the
lower bound. A shortening by just one when two are possible suffices.
Do not assume all identity relations have even length.

## 2. Compiler

* Shorten a supplied word by scanning all intervals in increasing
  length, using the local trial on each one. Restart after the first
  verified strict shortening. Stop when a complete scan makes none.
  The empty word is allowed. At most s+1 restarts are possible. If
  anything is still shortenable at the end, an interval of minimum
  nongeodesic length is critical. Thus, absent missed promises, the
  resulting length is the true minimum. No ordering of the shortening
  choices matters.
* Let x be the resulting residual word of minimum length m. If m=0,
  finish. Otherwise try letters b of G in the public order. Shorten
  the supplied spelling b x as above. Accept the first b for which
  the resulting length is m-1, print b in the output buffer, and
  continue with that shortened word as the new residual. The current
  first letter always allows a cancellation; use verified direct
  cancellation or revert to the original input on a malfunction.

Indeed the length of b x is at least m-1 **after minimization**, and
this bound is attained exactly when a geodesic for x starts with b.
The residual product is then forced. By induction the result is the
lexicographically least of the shortest spellings of the original
permutation. This is why tied geodesics do **not** require a separate
comparison, canonicalization of every move, or a diameter bound.
No query has length above s+1. The extra letter is essential to this
form of the argument: the first probe can be longer than the original.

There are O((1+s |G|)(s+2)^3) interval calls. Use ceil(n^2 N^c)
independent trials per call if randomized. Even conditional on the
past the chance of a missed promised call is <=exp(-n^2). The union
bound uses only this polynomial number of adaptive calls, not the
number of possible words. Every accept is verified; enforce the
iteration limits and verify the whole final word. On a malfunction
use the original. This gives bounded poly(N,s) time and space and
exact functionality for every tape. The deterministic case has no
exceptional event.

For n>=2 pad deterministically to
max(s,2^floor((1-epsilon)n))+6 for any fixed rational 0<epsilon<1.
NOT pairs and C A C A B of length five suffice, for
A=NOT on wire 1, B=NOT on wire 2 and C=CNOT 1->2, since C A C=A B.
At n=0 emit empty and at n=1 use the shortest equivalent spelling,
with the unavoidable parity exception. No extra wire. Except on the
union event the whole word, including padding, depends only on the
permutation. For q=poly(N) fresh calls on either spelling, the total
variation bound between the two experiments is at most twice q times
the one-call failure bound, negligible in N. This also covers both
input descriptions as side information and nonuniform tests. Local
search traces and lengths of probes are not outputs.

## 3. A finite dictionary of permutations represents many words

The following is one concrete local rule. Build a poly(N,s)-size set
D(u) of n-wire permutation tables. Include the identity, the letters,
and every contiguous subword product, in particular the root. Other
entries need **not** come with spellings. Call v visible if it has
some ordered binary bracketing all of whose nodes, including leaves
and root, have products in D(u). The empty word is visible. There is
no condition on all prefixes of v. The bracketing and spelling can
depend on u. If every critical u has one visible strictly shorter
spelling, Section 2 applies.

To implement this, store one witness per (length, product) up to
m-1. Start with empty and the letters. For every split into two
positive lengths concatenate any two available entries and retain
one result if the product is in D. By induction on a binary tree this
loses no attainable entry: a parent checks only lengths and products.
Conversely all witnesses expand to legal words. A direct triple loop
over lengths and pairs of entries, using table multiplication, exact
comparison and even linear scans for membership, costs poly(N,s).
Saving the lexicographically least word per entry also works but is
not required. The local rule can use the union of many such tables,
including independently sampled tables, with a work cap.

For example, take all products described by at most C n bits of
indices of intervals of u, orientations and extra gate names, with
unambiguous delimiters. This includes products of O(n/log(n+2))
arbitrarily placed factors of these kinds for any fixed polynomial
s (choose C accordingly). Every entry is explicit and the cost is
poly(N,s) for fixed C. The budget is **per node**, not shared across
the bracketing. Thus both of these are sufficient, not necessary:

1. Each prefix product of a shorter representative is within
   O(n/log(n+2)) gates of **some** subword of u, with independent
   choices of anchors. Use a left-associated parse.
2. A shorter representative can be assembled by joining adjacent
   pieces whose products, at each join, can each be expressed with
   this many subword factors and gates. There need not be a single
   alignment or a bound on the number of joins using fresh advice.

The first follows, for instance, from a rewrite diagram joining the
two words in which every vertex along the shorter side is within
that graph distance of the original side; read the path labels from
an original prefix. In a fixed-slot layout with blanks, another
sufficient condition is a chain of product-preserving replacements:
for each cut, sum the lengths of the portions on its left in both
the old and the new interval over replacements straddling that cut.
If the sum is O(n/log(n+2)) at every cut, the new prefix at the cut
equals the old prefix times a word of at most this length. Indeed at
one change it is multiplied on the right by the inverse old portion
times the new portion. Changes wholly to one side have no effect.
No bound on the total number of edits across the layout is needed.

## 4. Scope and remaining step

For u of length <=2r+1 with D containing all products of <=r
gates (r>=1), every shorter candidate is visible: split into halves
of length <=r and use the known root, including the trivial cases
of zero and one gate. This is only the short range. In general an
independent reason for a short visible **replacement** is required;
the fact that the product of u itself is in the dictionary gives no
such reason. In particular a path of many small relations alone
does not bound the per-cut sums.

Nothing requires the search to work on all pairs, let alone to
transport an arbitrary given spelling to another specified one.
The unresolved universal question for this method is whether one
can supply polynomial-size dictionaries with a visible strict
shortening on the two-geodesic-flank promise, or a different way to
perform that local operation. For a subclass, the promise must hold
also for critical intervals reached by the probes in Section 2, not
just intervals in the original inputs. Equivalently, one can prove
it along all reached computations of the deterministic algorithm
with promised calls always successful, or use the uniform version.

## 5. A small dictionary needs more than the original segments

**Refuted for the literal dictionary, every n>=3.** D consisting of
all letters, the identity, the products of intervals of u and their
inverses does not suffice in Section 3. Index wires from 0. Put
A=NOT 0, B=NOT 1, C=CNOT 0->2, D'=CNOT 0->1. Then

    u = A B C D',             v = D' A C.

Both flip bit 0, add 1+x_0 to bit 1 and add x_0 to bit 2.
In particular distance is three, since each changed output requires
its own gate. The prefix A B C also changes three outputs. The
suffix B C D' changes two, but cannot use only two gates: with 0
unchanged throughout and one gate on 1, the increment 1+x_0 is
not an allowed positive control function. If 2 has already changed,
its new value x_2+x_0 is still a free coordinate at fixed x_0.
The extra wires are equally free. Thus u is critical.

Any three-letter answer must write each changed coordinate once.
The increment at its unique write is a function of the other
current coordinates, which are free since the current map is a
permutation. For 0 it must be constant one. For 1 it must be
the positive literal on 0 **after** 0 was flipped; before that
the required negative literal cannot be used. Likewise 2 must
use the literal on 0 **before** its flip. Hence v is the unique
short answer. A binary bracketing must use D' A or A C. Neither
product is in the dictionary: for changed outputs {0,1} the
only matching interval is A B, which has constant increments;
no interval changes just {0,2}. Inversion preserves which output
coordinates are pointwise unchanged by a permutation. This
proves the exclusion and explains why interval permutations and
all individual positive gates are not enough even with free
choice of bracketing. Allowing products of two arbitrary letters
already resolves this example. It says nothing negative about
the C n-bit dictionary of Section 3.

**Finite checks.** [Script](check_shortening.py) and
[raw output](shortening-results.json). For n=0,1,2,3 build
ordered breadth-first tables. For every endpoint, use a local
rule that returns a shortest factor by reversing the reference
spelling of its inverse, only at the first reducible interval.
The final greedy algorithm agrees with ordered breadth-first
search on the reference spelling and (n>=1) a longer spelling
using this opposite convention and an extra NOT pair. There are
35,988 endpoints at n=3 where the two geodesic conventions differ.

Separately count all critical words without enumerating every
spelling. For interior product p sum the shortest-spelling counts
over pairs of letters a,b such that a p and p b both have distance
d(p)+1, while a p b has distance below d(p)+2. Each critical
word occurs exactly once with its own interior spelling. This
gives 56 at n=2 and 2,348,274 at n=3, with both drops in (41.1).
Test literal-dictionary parseability in length then alphabet order
up to the first miss: all 56 pass at n=2, and the 280th test at
n=3 gives the example above. The table providing the local rule
in the first experiment is only a finite reference. It is not
the dictionary in the second experiment or a general procedure.
