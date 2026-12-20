# Q127. Arbitrary placement of a linear number of repeated writes

20 December 2026. **Restricted unconditional construction.**
[Q125](batch-or-branch.md), [weighted search and gate model,
Q126](weighted-sweeps.md), [two-list join, Q124](one-sided-sweep.md).
This strengthens Q126 Section 6. The proof uses a different search,
not the assumption that the earlier search automatically works.

## 1. Statement

Fix any polynomial source bound s. Use n wires, N=2^n, positive
NOT/CNOT/Toffoli words (distinct wires, rightmost acts first).
Suppose the endpoint in **some** independent affine input and output
coordinates X,Y is computed by a sequence of operations

    register[i] += Q(other current register bits)     over F2,

with arbitrary targets, order, and polynomials of degree at most two.
Put b=floor(n/2^20), g=floor(b/4), and suppose eventually

    h = sum_i max(0, number of writes to i - 1) <= g-2.

**Theorem.** There is a bounded deterministic poly(N,s) compiler that
outputs the exact given permutation on n wires with common eventual
length 2^floor((1-2^(-26))n). For each qualifying permutation, all
its source words give **identical complete outputs**, regardless of
their lengths, gate structure and number of writes. Hence the gap in
comparison B, even given both sources and any number of fresh calls,
is zero on this class. For nonqualifying permutations only length
and correctness are promised. Neither a basis nor a schedule is given.

Only the *existence* of the representation matters. In particular,
a single operation above can expand to quadratically many elementary
gates. The bound is on excess **target updates** in this representation,
not the number of literal Toffolis. This does not cover every circuit
of polynomial size. The constant in g is conservative.

## 2. Timestamp search

Use the full lists, cut, short lists, fiber argument and polynomial
tags of Q126 Section 6. **Do not assume any sum bound on degrees.**
The full lists still permit unrestricted degree-g greedy extension
for the wide join, and the same cut still gives at most h latent
bits. We change only how to find the short lists or cheap batches.
Set K=4096. At each step of the search in one direction, branch
first on an integer timestamp t between the last timestamp and g
inclusive, starting at 0. Keep all intermediate nodes as in Q125.

The base variables are the raw side (say x) and the p single labels
already chosen. Write z_1,...,z_m for the previous batch labels in
order of selection, with nondecreasing timestamps t_1,...,t_m.
Use the following dictionary of squarefree monomials on all these
variables:

    total degree <= g;
    for each i=1,...,m the number of factors among z_i,...,z_m
    is at most 2+t-t_i.                                          (127.1)

Compute all eligible new masks by elimination on these columns.
This still includes the whole chosen span W, since linear monomials
are allowed. Use Q125's branching on the eligible space modulo W:
if its dimension is >=K, append K independent masks at time t in
one batch, without internal dependencies. Otherwise branch on all
nonzero cosets, appending one representative as a single. Stop at
ceil(5n/8) singles or at least n/8 batch bits. These trees still
have at most

    (n+1) binom(n+g,g) 2^(Kn)

nodes per side. In particular, guessing a clock is different from
choosing n independent numbers in [0,g].

## 3. Why an honest path exists

Follow the actual chronology on one side, with the dummy updates
for untouched bits. Call nonfinal writes hidden. Consume each final
write whose mask is already in W, fixing **at that instant** an
expression for its actual value as an affine combination of the
then available single and batch labels. Never change this expression.
The constant is due to the outer affine coordinates. When a hidden
write occurs, keep its rule with references to raw inputs, previously
consumed final writes and earlier hidden writes. This is a witness
argument; the compiler knows none of these expressions.

Just before the next uncovered final write in the short list, take t
equal to the number of hidden writes already consumed. Its rule
expanded by eliminating hidden values, latest first and reducing
squares at every step, has total degree <=2+t<=g. Fix any earlier
batch index i. At the time its batch was appended, t_i hidden writes
had already been consumed. None of those t_i values, even after
expansion, uses any z_j with j>=i. The frozen expressions for final
writes are essential here. To bound the suffix degree, substitute
only the subsequent t-t_i hidden values first. Each of these
squarefree substitutions increases *total* degree by at most one
while the older hidden values are still formal variables. Now the
older values involve no suffix variables and cannot increase the
degree in that suffix. This proves (127.1) for every i on the same
expanded expression. Thus the intended mask is eligible.

A single step can cover it by the correct coset, advancing the
number of consumed final writes by at least one. A batch that
does not cover it can be followed by another attempt at the same
timestamp. If a batch covers one or several true writes, consume
them in actual order, intervening hidden writes included. These
choices preserve the invariant. The single cutoff cannot be
exhausted too soon since the true short list has length at most
ceil(n/2). Apply the same proof to the reverse sequence. Thus
either one side reaches the batch cutoff, or both short lists
are contained in chosen spans. In the latter case apply the
narrow join of Q126 Section 3, including the common polynomial
tags for the at most h missing register coordinates.

## 4. Literal price with time charged only once

On a wide branch recover the batch labels from x and all the
singles, treating the latter as independent inputs. Use descending
Horner expansion as in Q125 Section 4, pruning every subtree
containing no monomial. Consider one bit appended at timestamp t
after m earlier batch bits. Put T=m+Kt and let
A0=poly(n) 2^(n/1000) bound all nonrecursive terms as in Q126
Section 4. For earlier bit i put Delta_i=t-t_i. An occurrence
of z_i has above it a subset of later variables that, together
with z_i, lies in an actual monomial. **The repetition cost of
this occurrence depends only on the operations above it, not
on the degree of the polynomial multiplying it.** In particular,
if a selected subset has size a, the path to z_i passes through
a+1 XORs and a+1 multiplications, each costing <=1024 copies
per argument. There are fewer than 2+Delta_i later variables
in that subset. With d_i=2+Delta_i, the number of copies of
the earlier program is at most

    2^(40 d_i) sum_(0<=a<d_i) binom(m-i,a)
        <= 2^(45 d_i+(m-i)/16).

All estimates count actual whole-product programs, not gates
with shared outputs. As in Q126, a linear-price XOR has only a
constant number of copies of each operand, independent of arity.

Claim that the price of this bit is <=2 A0 2^((T+K/2)/4).
For an earlier batch containing i its midpoint with its own
clock charge was at most

    m-(m-i)/2+K t_i = T-(m-i)/2-K Delta_i.

Substitute the claimed bound inductively for the previous
programs. After extracting 2 A0 2^(T/4), the total contribution
of all substituted copies is bounded by

    sum_(i=1)^m 2^(90-(K/4-45) Delta_i-(m-i)/16)
        <= 32 times 2^90 <= 2^(K/8)/2.

This leaves room for A0 as well and proves the induction. In
particular, **all** the hidden time costs at most Kg/4 in the
exponent, even if the same early hidden value is used in every
subsequent equation. The price bound holds on arbitrary branches
of this search, not just on the honest path.

## 5. Conclusion and scope

With u batch bits the price of all recovered labels is at most
poly(n) 2^(n/1000+(u+Kg)/4). Use Q126 Section 5 with the exact
same graph verification and greedy reverse list of length
floor(7n/8), reversing the table if the wide branch is on that
side. There are u<n/8+K batch bits; the complement still has
length >0.23n eventually. The wide-side dimension surcharge
plus literal exponent is now at most

    n-3u/4+Kg/4+2n/1000 <= 0.92n,

since Kg<=n/1024. The other side and the narrow alternative
are unchanged. Q124 Section 3 and Q126 Sections 3 and 5 give
the asserted public length with exponential slack. Apply the
same deterministic table verification, finite conventions,
fallback and padding as Q125. No hidden information is used
for choosing the output, proving the comparison statement.

In particular, no bound on the cumulative sizes of cones from
Q126 Section 6 is needed. This is *not* an implication from
arbitrary degree-g lists: (127.1) is an extra property proved
using the order in which the reversible register changes.
