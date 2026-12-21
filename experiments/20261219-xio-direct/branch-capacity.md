# Q150. Changing the filter after each partial decision

21 December 2026 on 146675c with the experiment delta.
[Contract](plan.md), [transport](frequency-transport.md),
[Gram filter](witness-envelope.md), [random cuts](random-cuts.md).
**Unconditional algorithm, counting and success identities. No
unrestricted lower bound on success.** No hardness premise.

We can make all of the tests at one stage disposable. The
quantity transferred to the next stage is an upper bound on
the *number of actual short spellings*, not the amplitude of
a fixed spelling. This allows different tests, different
charts of the description and different internal memory at
different children. In particular we need neither an upper
bound on a product of projection costs as in Q149 nor a
compact representation of the accumulated product of filters.
The new cost is different: too many branches can have positive
capacity but no actual spelling. A positive capacity is not
a feasibility certificate.

## 1. Input and computation

Take positive n-wire NOT/CNOT/Toffoli with distinct wires,
rightmost gate first, N=2^n, any fixed polynomial size bound s,
the Q148 alphabet of a letters including a blank, T=max(1,s(n))
slots in execution order. All matrices for images use inputs as
rows. Fix 0<eta<=1/16 rational, W=2^floor((1/2-eta)n). Read
the endpoint P, not a particular witness. The spelling universe
is the a^T strings d, of which G={d:Q_d=P} is nonempty.

Use any public tree of restrictions, allowed to depend on P
and earlier choices. A cell C is the set of all descriptions
consistent with the restrictions on its branch. All children
partition C. At a node one may try polynomially many partitions
of polynomial branching, with depth polynomial in N,s. The
algorithm will evaluate only a bounded number of nodes, not
the whole tree. Here are specific choices requiring no input
other than P,n,s.

* Use subsets of allowed letters in each slot. Split by the exact
  assignments on a block of at most floor(c n/ceil(log2 a))
  undecided slots (at least one), any fixed c>0. All blocks
  of such size including noncontiguous ones can be tried:
  T^O(n/log a) and a^O(n/log a) are polynomial in N for the
  fixed source polynomial and this alphabet. Reveal at least
  one new slot in a split.
* Alternatively group letters into disjoint consecutive blocks
  of this size. For each block enumerate its entire alphabet,
  collapse words of identical endpoint into one choice with
  their multiplicity, and split by block endpoints. The exact
  transitions are known products of actual short words.
  Multiplicities are counts of distinct original strings, not
  independent fresh choices at each later table lookup.
  When all block endpoints are fixed the whole cell consists
  either of solutions or of nonsolutions. Printing any actual
  expansion then costs at most T slots. More generally one can
  restrict consecutive intervals by endpoint conditions where
  the combined deterministic state space stays polynomial.

For a cell maintain a finite menu of nonnegative rational
weights w on descriptions such that w(d)=1 on G within the
cell. Outside C their values do not matter. Include the
constant one. Every child inherits the entire parent menu
restricted to that child, and can add more choices within
the public polynomial cap. Each weight on its cell must have
a public polynomial-width rational matrix product for its
counting sums with the residual features below. Use polynomial
bit lengths. For signed-list extraction below use actual
nonnegative paths, e.g. deterministic recognizers, positive
matrix products or fixed sums of squared amplitudes as in
Q148. For a general nonnegative scalar matrix product the
prefix elimination in Section 2 works as well.

An explicit menu takes all ordered tuples of at most a fixed
number k of source points and gives a description weight one
if it agrees with P on the tuple, zero otherwise. Deterministic
memory at most N^k suffices; multiply it by the cell recognizer
as needed. Importantly, the tuple chosen at one cell does not
have to be remembered together with the tuple chosen at the
next. The menu takes a minimum, not a product. Also allow
squares of filters fit to ancestors, and fixed-size products
thereof. Recompute new filters from the base weights only
when using them as new menu entries, so neither their width
nor their precision grows recursively.

## 2. Capacity and list extraction

Put r_xy(d)=Q_d(x,y)-P(x,y) and take all real functions Z of
the form 1 plus a linear combination of the r_xy. Define

    m_w(C) = min_Z sum_(d in C) w(d) Z(d)^2,
    g(C) = min_w m_w(C),     M_w(C) = sum_(d in C) w(d).

Use rational projection in the weighted inner product of Q148,
even on singular data. For zero total weight take Z=1, m=0.
As before Z(d)=1 on every true description by construction.
All solutions and costs can be computed exactly by the coupled
tensor contractions and Gram elimination there.

If some w has m_w>0 and M_w<=W^2 m_w, stop at once with a
signed list of actual words implementing P of price <=W. The
identities are

    sum w Z = m_w,                 sum w Z Q_d = m_w P.

Normalize by m_w and apply Cauchy-Schwarz. The sums are over C.
To compress the list use prefix elimination as in Q148, taking
uniform extensions of slots with the cell predicate and weight
as terminal functions. Preserve means of 1, w 1_C, w 1_C Z,
w 1_C Z^2, w 1_C Z Q_d. Zero-weight retained words do not
contribute. Nonnegativity is required only on the final
weighted words, not entrywise on the auxiliary matrices.
No bound on the number of unsuccessful words in C is needed
for this exit. A list can even be extracted in a cell with
no true spelling, so do this before pruning.

For every partition C_j, not just the one used by the search,

    |C intersect G| <= g(C) <= |C|,    sum_j g(C_j) <= g(C).     (150.1)

Indeed every summand at a true description is one, and w=Z=1
is available. A minimizing w,Z at C is feasible separately in
every child, with the same values. Sum the resulting bounds.
Changing w in a child cannot hurt. The same proof allows extra
linear residuals vanishing on G in the counting minimum, if
inherited and evaluable, provided the image residuals are kept
for (148.1).

**Integer and orbit discount.** For a partition system in which
the number of solutions in each C is a multiple of a known
positive integer b_C, define

    H(C) = b_C floor(g(C)/b_C).

Take b_C=1 by default. In the block version use the product of
the multiplicities of the fixed block endpoints. Require b_C
to divide all child b_Cj. Then (150.1) holds with H: the sum
of child H is a multiple of b_C no larger than g(C). In
particular H=0 soundly removes a cell even when g is nonzero.
A terminal cell homogeneous for the product has H equal to
its actual number of true descriptions (one residual is a
constant nonzero in a nonmatching cell). For block endpoints
this argument does not require the *weights* to be constant
inside equivalent spelling classes.

## 3. A public algorithm and exact work bound

At a nonterminal node use any fixed public tie-breaking order.
Below, use the capacity rule even if the early list exit is
available to define a reference search; the implementation
also checks the early exit and can only improve success.

1. For each trial partition compute B=sum_j H(C_j). Choose
   one minimizing B. If B=0 reject the branch. This is safe
   by (150.1), even if H(C)>0.
2. Otherwise choose child j with probability H(C_j)/B,
   ignoring zeros. Repeat in that cell. At a terminal cell
   verify its common endpoint, retaining a canonical actual
   proper-length representative on success.

Each attempt uses bounded poly(N,s) work with public polynomial
caps, including all trial partitions evaluated at each visited
node. Child probabilities are ratios of integers <=a^T. For
exact ideal draws sample uniformly below B by binary rejection
with ceil(log2 B) bits; B=1 is deterministic. Use at most n^2
tries per draw and discard an exhausted attempt. Each exhaustion
costs <=2^(-n^2) and the union bound remains negligible in N.
Alternatively use the deterministic procedure below.

For the ideal reference search define the rebate R(C)=H(C)/B
at any continued node; R(C)>=1. For d in G write R_d for
the product of those rebates on its route. This can be computed
on an individual spelling without exploring the tree. The
unconditional ideal terminal-success probability is exactly

    p = sum_(d in G) R_d / H(root).                              (150.2)

Indeed the probability of reaching a particular true terminal
cell is H(leaf) R_d/H(root) by multiplication. Its H equals the
number of true words there, each with the same R_d. True paths
are never pruned. False branches might die with positive
capacity, so one must not set the sum in (150.2) to one.
This accounting is unaffected by repeated physical words in
different leaves; the partition is of padded strings.

**A sufficient log bound.** For any distribution pi on G
used only in the proof, with natural entropy Ent(pi), Jensen
on the support gives

    log p >= Ent(pi) - log H(root) + E_pi log R_d.                (150.3)

This includes a single witness. It also lets a large equivalent
class of spellings pay for part of the deficit. If the right
side is >=-c0 log N for a fixed c0 on all promised endpoints,
use ceil(N^c0) n^2 independent attempts. More generally it
suffices to prove that early extraction succeeds that often.
Neither event needs a supplied witness for **running** the
sampler.

**Deterministic high-probability branches.** Store the reference
mass reaching each node as a rational. Explore only nodes with
mass >=1/J for a polynomial J. There are at most J such nodes
at each level, by disjointness, and a descendant never has
larger mass. If a single true terminal cell has probability
>=1/J, this finds it with no sampling. Charge all tested
children of these nodes. Also a cell with H<=J can be solved
locally by exploring *all* its positive descendants: at each
depth the sum of their capacities is <=J, and each counts at
least one. This can be done at polynomially many starting
cells including cells on a sampled branch.

Use the Q142 compiler for the signed exit (T<=N^(eta/4)
eventually), or pad a verified actual word to the same common
length. Take its finite startup and padding conventions, common
maximum with s(n)+6 for n>=2, empty at n=0, endpoint parity at
n=1. These give exact same-wire words on every tape. If the
attempts fail, use padded source with no comparison claim on
that branch. On identical tapes, successful words agree for
any two equivalent inputs including unequal lengths. With
the success bound above this gives negligible-in-N gap even
on the complete words with both inputs given, for any nonuniform
poly(N) tests and poly(N) calls. No assumption is used.

**First unproved step.** It is not known how to control the
excess at the root over the actual number of solutions after
deducting the log rebates, or prove enough early signed exits,
for arbitrary polynomial-size descriptions. In particular a
menu testing all single trajectories does not amount to
conditioning simultaneously on all of them. A false branch
having nonzero fitted mass can consume almost all of the
search probability. This is a new way to account for the
cost, not a bound for unrestricted B.

## 4. Checks

At 146675c with the experiment delta, standard library,
Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_branch_capacity.py

[Script](check_branch_capacity.py), [raw counts](branch-capacity-results.json).
On two wires, a=5 (blank, two NOTs, two CNOTs), T=4, compare
three fixed consecutive block layouts (1,1,1,1), (2,1,1) and
(2,2), each with either just the constant weight or also each
one-point indicator. All 24 endpoints were reached by some
description. The exact mass obtained by forward branching
equaled (150.2) on every target, computed separately by
iterating the 625 actual descriptions per layout and menu.
At a prefix with permutation U, the implementation uses the
remaining product U^{-1} P in chronological matrix order.
This permutes the set of probe starting points, so taking the
minimum over all single points still gives the stated rule.

For four single slots without probes, 15 positive-capacity
children had no solution, and the success probability was
below one for 10 targets (minimum 6/11). The one-point menu
removed these failures. Both layouts starting with a
two-slot block also had probability one even without probes.
These are the fixed-schedule **reference** probabilities
without early signed extraction, not an experiment on large
sizes, a comparison of distributions or an asymptotic claim.
