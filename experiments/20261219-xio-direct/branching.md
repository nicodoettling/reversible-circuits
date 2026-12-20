# Q34. Adaptive branching, even with ambiguous witnesses

20 December 2026. **Author proof, unconditional at restricted scope.**
Use the [December B](plan.md) model and the internally reviewed
[Q32](fixed-subcubes.md). The additional ingredient is the
[cylinder construction](review-q9-q11/cylinders.md) of Leibniz,
Sections 1-5, in this fork. No supplied branching program, ordering,
witnesses, or partition are inputs to the algorithm.

## 1. Statement

Fix rational 0<alpha<=1 and integer C>=1. Let N=2^n. For each of the
forward and inverse permutations of an n-wire positive NOT, CNOT and
Toffoli word of any fixed polynomial length bound s(n), rightmost first,
take the n output bits or any independent binary masks on the outputs.
Use the following criterion **separately for every bit**. The allowed
parameters below are uniform constants.

The bit or its complement is accepted by an acyclic branching program:
a finite DAG with one start and one accepting sink, with each edge
unconditional or guarded by one literal. Acceptance means existence
of a path whose guards hold. Neither determinism nor a bound on the
number of accepting paths is required. We count vertices and edges
in its size B. There is a set H of m>=alpha n input positions for which

    sum_{i in H} max_{paths} (# of tests of i on that path) <= C m.  (34.1)

Use syntactic paths, including inconsistent ones; discard vertices
outside all start-to-accept paths in the unguarded graph. Different
positions can attain their maxima on different paths. There is **no**
bound on the reads of other positions. In particular any fixed
syntactic read-k branching program works, in arbitrary adaptive
order, and it suffices to have such a bound on just a fixed positive
fraction of the inputs. Arbitrary gates on positions outside H can
even be included in the guards, e.g. a guard may use all those bits
and one additional H-bit. Use the same accounting of tests of H.

It suffices that B=2^o(n), in particular polynomial size. More
precisely put

    delta = alpha/2,       k=2C+1,
    gamma = delta / (k 2^(k+24)),    g=floor(gamma n),
    W=2^g,       E=N/2^(8g).

It suffices that 1+2 B^(k-1) <= W. The program can even disagree
with its target on <=E inputs. The H's, graphs, error sets, and
all the masks may differ between the bits and the two directions.
The conclusion is deterministic bounded poly(N,s) compilation, on
the same n wires, to the identical whole positive word for all
equivalent spellings with such endpoints, including unequal lengths.
It has eventual public length 2^floor((1-gamma/64)n), exact
correctness on all inputs and tapes and zero gap with the two
spellings and any number of fresh calls. Finite conventions, the
one-wire exception and exact fallback outside the class are Q32's.

## 2. Split by the progress of the DAG, not by a fixed input order

An empty accepting graph gives a constant sign. Otherwise for each
vertex v let p_i(v) be the largest number of tests of position i on
an unguarded path from the start to v. Mark the vertex with

    p(v)=sum_{i in H} p_i(v),    j(v)=floor(p(v)/b),
    b=floor(m/2).

Use large enough n that b>=2. Each p_i is nondecreasing along edges
and increases by at least one on an edge testing i. It can jump by
more, since another incoming path may test i much more often.
All p(v) are <=C m by extending prefixes to the accepting sink.
Consequently 0<=j(v)<=2C eventually, including odd m (take b>C).
The start is in band zero. For each path to acceptance record the
**edge** at every strict increase of j. This specifies both endpoints
and its guard, even when some bands are skipped. There are at most
k-1 recorded edges. The number of possible lists is at most B^(k-1)
using the edge indices and a blank symbol (B counts vertices too).

For a fixed list, consider the intervals from the start to the
first recorded edge's tail, from each recorded head to the next
tail, and finally to the accepting sink. A structurally impossible
list contributes zero. Every interval from u to v stays in one
band; monotonicity enforces this for all its possible paths.
Every H-bit appearing on **any** of those paths must satisfy
p_i(v)>p_i(u). Therefore the whole interval's reachability test
uses at most

    |{i in H : p_i(v)>p_i(u)}| <= p(v)-p(u) <= b-1

different H-bits. This bounds the union over alternative paths,
which is stronger than just bounding the tests of one path. Append
the following recorded edge's guard, if present, to this test.
At most b H-bits are used, so at least m-b>=delta n input positions
are omitted. This argument also handles empty intervals, and uses
the guard only once on an edge making an arbitrarily large jump.

Let I_l be the product of those at most k Boolean tests for list l.
It equals the indicator of an accepting path with exactly that
list: the interval paths concatenate on the **same input**, and
conversely every accepting path gives such witnesses. In particular
the sign of the bit as (-1)^acceptance is the sign of

    1 - 2 sum_l I_l .                                              (34.2)

The margin is at least one, even if the same input has many
accepting paths and many different lists. No averaging over
independent path choices is being invoked. Reverse the sign for a
complement. The calculation does not attempt to express OR as
a sum **equal** to its Boolean value.

For each Boolean factor h use h=(1+(2h-1))/2. Thus I_l is a convex
combination of products of k sign functions, each factor omitting
at least delta n input bits. Pad with ones. The total absolute mass
of (34.2) is at most 1+2 B^(k-1), including the constant. This is
exactly condition 2 of the cylinder construction, with the original
exception set of the bit. In particular even knowledge of H is
unnecessary. The construction finds a common live coordinate set
per direction on the **actual** truth tables, constructs short exact
votes on their restrictions with point corrections and uses Q32.
All choices and charges are table-only. This proves Section 1.

## 3. Other consequences and boundary of the argument

* A bounded-error randomized version works if fixing the coins gives
  deterministic programs satisfying the same bound, and the correctness
  advantage on every nonexceptional input is at least a constant.
  For deterministic programs the interval list is unique on acceptance;
  (34.2) is exactly the sign. Averaging over the coins and dividing by
  twice the advantage restores margin one, multiplying the mass bound
  by that reciprocal. Allow that factor in the displayed size test.
  Simply averaging unnormalized ambiguous scores is not justified.
* More generally one can take the OR of any list of programs for
  which the **sum** of the numbers of edge lists fits (W-1)/2.
  Each H can be different. For the randomized conclusion an
  unambiguous accepting program suffices in place of a deterministic
  one. For the OR conclusion errors must be charged on the resulting
  OR, not forgotten across the individual programs.
* In the read-once case with H all coordinates, the argument needs
  no special ordering at joins. At a vertex a variable read somewhere
  in its past cannot be read in its future. A deterministic program
  that never retests on any actual run in the ordinary binary query
  model is syntactically read-once on reachable paths: the first
  offending query has a prefix of distinct tests, hence a realizable
  prefix. This last conversion is not assumed for general k or
  general edge guards.
* A linear bound on the length of each individual path does not
  imply (34.1): first choose a position, then test only that bit n
  times. This says nothing against a different, simpler program for
  the resulting function. No reduction of arbitrary polynomial-size
  reversible endpoints to the hypothesis has been established.
