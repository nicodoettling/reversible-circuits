# Exact Q135 reader by finding and checking intermediate bits

2026-12-20, role 1, checkout 146675c. **Keep, restricted author
proof.** [Q135 Section 1](../flat-vote.md), not a rank condition
on its answers. See [the unmasked reduction](q135-unmasked.md)
for a different sufficient task when exact recovery is too much.
This construction gives one actual table-only algorithm. It permits
long sequential evaluation with unrestricted sharing. It does not
give the necessary visibility of intermediate signals for every
polynomial source.

## 1. Parameters and result

Positive NOT/CNOT/Toffoli words on n wires with distinct wires,
unordered controls, rightmost gate first, N=2^n, any fixed
polynomial bound s(n) (also allow s(n)+3 as in Q135).
Take the draft's

    0 < beta <= 1/64 fixed rational,  r=floor(beta n),
    J=2^r, k=floor(n/2)-2r, L=2^(k-3r), rho=2^(-floor(r/4096)).

For every affine injection F on k bits and **every** mask M,
including any mask given by a short description evaluable in
poly(N), the algorithm below gives the exact answer

    XOR_j M[j] f(F(u,j)),   f(x)=first bit of P(x),

by an ordinary Boolean formula of <=L nodes on passing tables.
It ignores i,z in (u,i,z). Thus the actual uniform signed score
is one even before taking absolute values. All ties and blanks
depend only on the common public table, F,M and public parameters.
This is equality of the complete joint law even for different
lengths, both sources given and any number of fresh calls.
No additional premise or access to a private trace is required.
It uses bounded poly(N,s) work. Use the Q135 law and comparison
conclusion only if the corresponding reader conditions are met
for every required bit and orientation. There is no assertion
about the transfer for a new mask distribution.

The same reader works at the initial side-task dimensions
k=floor(n/8), r=floor(beta k), beta<=1/8 by using the same
budget relative to k,r. The guaranteed inequality k-4r>=n/16-O(1)
then replaces k-4r>=13n/32-O(1).

## 2. Concrete class and a broader model

Fix an integer constant C>=1. Write a=log2(n+2), b=log2(a+2).
Take a deterministic public list of

    m <= C n a / b^2

Boolean signals on the n-bit domain, including the requested bit.
For example take **the n output bits themselves**, optionally
adding x_i+P_i(x), or other table-derived labels. The order and
the meaning of the helper signals can be unknown. What is given
to the search is just their values, computed from the common table.

**Structural guarantee.** Suppose some acyclic definitions of
these m signals exist (one may also use just a sublist containing
the requested bit). Signal y is an arbitrary function of t_y
earlier signals and raw inputs x, with

    sum_y (1+t_y) <= C n a / b^2,            max_y t_y <= n/b.    (1)

When m<=C n we may instead take max_y t_y=o(n).

For every fixed assignment to its t_y parents the remaining
function of x must lie in an allowed binary linear space. A
single space per signal suffices; spaces may vary between signals
and may be chosen from a deterministic poly(N)-size public menu.
Assume basis tables computable in bounded poly(N) work, and that
any member can be printed given its coefficients as a formula
of size <=W in bounded poly(N) work. Take

    W <= 2^(k-4r-delta n)

for a fixed delta>0. The output score is one eventually, with
price <=J (W+1) 2^o(n). All maps, coefficients and predecessor
choices can be different. The hidden description need not be
selected or recovered, nor need it be the supplied spelling.
The algorithm can simply enforce the final price cap and verify.

Examples of menus:

* All tables on a subset of <=floor(k-4r-2 delta n) original
  input positions, independently chosen per signal. Enumerate
  all subsets. Use point indicators on the subset. No degree,
  order or circuit restriction on the table entries.
* Sums of polynomially many publicly grouped such tables, or
  all squarefree polynomials on the n original inputs through
  degree p with sum_{j<=p} binom(n,j) <=2^(k-4r-2 delta n).
  Direct monomials suffice. This permits dependencies on **all**
  n inputs and even p proportional to n. A spanning list rather
  than a basis works as well.

**Gate example.** Update a target once by adding an arbitrary
function of a set of currently untouched controls and t_y earlier
finished targets. Require only (1) on the latter and the stated
subset bound on the former. Include the old target as a free
additional affine summand in the menu. Unchanged bits are affine.
Permit arbitrarily complicated polynomial-length positive NCT
implementations within an update, provided the other wires are
restored. An unknown wire order, wire permutations and an arbitrary
input affine basis with a polynomial menu in **degree** instead of
support are allowed: fixed-parent coefficients still have that
degree after affine substitution. In the support version one needs
the raw control subsets to be in the tried menu. Output linear
mixing is not automatic: it must leave the required signals in the
public list. For the reverse of the ordinary controlled-update
example apply the same bound on the numbers of controls used as
earlier finished targets in **reverse**; the forward bound alone
need not say that. This is one source class, not a gate-count
claim for arbitrary words.

In particular there can be an unknown chain through all n output
labels, arbitrary fan-out, and a separate high-degree raw predicate
per label, without knowing any of the wiring. The proof does not
charge an exponential lookup once per edge of a path. Reusing the
value on a guessed setting of the parents is what permits W to be
exponential. This is distinct from requiring a rank bound on the
answer matrix or an explicitly supplied small formula.

## 3. Finding formulas between guessed bits

For the algorithm use cap L throughout, discarding larger formulas.
Try subsets B of the public signal list as potential intermediate
bits to guess. A sufficient search size bound is in Section 4.
For each trial start with no named bits available. All **values**
are known from the table; "available" means eligible as cost-one
input variables in an expression, not available on the physical
wires. Repeat the following procedure.

Given the currently available set A contained in B, find low-cost
expressions for all signals in terms of x and the A bits. Initially
the A bits have leaf expressions. For any signal y and proposed
ordered set of distinct parents P (one canonical order per subset
suffices), test the following rule. For each of the 2^|P| parent
patterns v, solve by elimination for coefficients representing y
as a member g_v of the chosen space **on the rows with P=v**.
Choose free coordinates zero; for an empty pattern one may use
zero. This is a linear problem on the actual signal tables.
Require all patterns, then form

    XOR_v [P=v] g_v(x).                                          (2)

These are identities on the true rows, not promised identities
on formal, independently assignable parent values. A fixed
constant D suffices to bound the expanded node cost by

    D 2^t (W+1+t+sum_{p in P} cost(p)),             t=|P|.        (3)

Use the best formula so far or a cheaper application of (2) to
expressions from the previous round. After m rounds this includes
all such expression trees of height <=m within the cap. A proof
by induction uses additive costs with positive multipliers, so a
cheaper child always substitutes. One may use the actual costs
rather than (3). No cyclic interpretation of a rule is needed.
Take all parent subsets up to |P|<=n/b (all when m<=C n).
When m grows superlinearly it would be
incorrect to loop over all 2^m subsets. In Section 4 we cap
the witness's maximum fan-in for this search explicitly.

To select the next member of B, take the cheapest remaining one
with a formula found by this procedure. Freeze its formula using
only earlier A bits, add it to A, and repeat. Reject a trial if
none can be selected. After all of B is selected, find the output
expression in the same manner. For each of the 2^|B| settings
of B, substitute its constants in those frozen formulas and the
output expression. AND the output with all equality checks that
the guessed bits are as computed, then XOR across settings.
For every x the true setting passes. In any wrong setting the
first wrong guessed bit fails by induction. Hence behavior off
the true rows of (2) does not matter. If the output is already
in B it may just be read from the guess.

The cost for f is at most poly(n) 2^|B| times the maximum frozen
price including the output. Substitute F(u,j) and sum at most J
copies selected by M[j], with polynomial overhead. Verify on the
entire table before offering the answer. Reject an oversized
expansion before constructing it. Empty, constant and singleton
cases use the same rules, including a constant zero for M=0.
Try all such public menus and keep a passing formula with fixed
ties or blank. Finite exceptions may use any verified in-budget
formula or blank, since the transfer requires the estimate only
eventually.

## 4. Why a cheap guessed set is found

Here are the graph and cost arguments in full. They concern a
**witness** only; no graph search and no topological ordering of
the public list are assumed. Expand vertex y into a directed
chain of 1+t_y vertices; dependency edges go from the last
vertex of a parent to the first of a child. There are

    Q <= C n a / b^2 vertices,    at most 2Q edges.

Use any topological order, with edge lengths its positive
position differences. For large n take h=ceil(a)^2 and the
disjoint length ranges

    [q,h^2 q),     q=(h^2)^i,   i>=0,   h^2 q <= sqrt(n).

There are at least a/(32b) ranges eventually, by taking logs.
Some range contains <=64 Q b/a edges. Delete their endpoints.
Also divide the order into successive intervals of length h q,
possibly ending with a shorter one, and delete the first q
positions of each. This deletes at most

    128 Q b/a + Q/h + q <= (128 C+2)n/b

vertices eventually. Any remaining edge of length <q stays
inside one interval; all other edges have length >=h^2 q. A
path can have at most Q/(h^2 q) of the latter. Between them it
visits at most h q vertices. Hence every surviving path has at
most Q/h+h q=o(n) vertices. The same holds for a graph with
no edges, taking an empty removal instead.

Put in B the original label of every touched chain, counting
each only once. Deleting these whole chains only helps. Thus
on the original graph avoiding B every path has

    sum over the path of (1+t_y) = o(n).

Take the earliest member of B not yet frozen in the witness's
order. Its witness can be expanded down to already available
B bits with **no other** member of B intervening. Each path
has weight o(n) even counting this last vertex, by (1). From
(3) the cost is <=(W+1) 2^o(n): at any node the normalized
cost, floored below at 1 after division by W+1, is at most
2^O(1+t_y) times the maximum such normalized child cost, using
1 for an empty list. This bound is multiplicative only in the
small factors, not W. The depth is at most m. Thus Section 3
always has a witness-priced next choice; it need not choose
that particular label. The same argument applies to the final
output after all of B. The total price is therefore

    J (W+1) 2^o(n) <= L

eventually. No factor for the number of attempted orders or
failed B's is printed. The full table fixes all truth values on
which selection and verification depend.

For specificity enumerate B up to floor((128C+3)n/b). Round
caps outward using integer log bounds or adequate rational
precision. For either this cap or the parent cap floor(n/b),
the log count of subsets from a list of m<=C n a/b^2 is O_C(n):
if the cap p is at least m/2 this follows from m<=2p;
otherwise sum through p is <=(p+1)(e m/p)^p and log(m/p)=O_C(b).
The alternative m<=C n permits enumerating all subsets directly.
Even all 2^|P| patterns, solving every slice equation on N rows,
the dynamic program, price caps and verifying all answers take
bounded poly(N,s) time, with constants allowed to depend on C.
The branch identity needs no guessed descriptor of length
m log m. If only a sublist is promised, use its graph for the
proof: an additional menu signal can only lower the best price
on already requested formulas.

**Variant.** One can add a separate large public dictionary of
poly(N) internal signals, with polynomially enumerable proposed
parent sets per signal, while keeping the small-list limit just
for B. Use as many expression rounds as there are dictionary
signals and the same cap. This works whenever some small named
B leaves o(n) path weights as above, including the last vertex.
The graph argument for (1) does not say where the cut lands in
an arbitrary enlarged dictionary. In particular it would be
invalid to enumerate n/b unknown masks out of all 2^n linear
forms on the outputs and call the search polynomial in N.

## 5. Scope

The actual circuit can be arbitrarily deeper than the found
formula. The count in (1) concerns reuse of previous observable
labels, not the number of gates computing a coefficient. There
is no prescribed parent wiring, no demand for the same reader
formula across masks, and no small-rank claim. A short spelling
alone does **not** make an internal value visible on a public
list, and it does not supply (1). Taking internal labels from
the supplied spelling would lose the comparison argument.
This is the first remaining gap on the exact approach. On the
weaker route one need only get substantial repeated row errors,
as in [the separate note](q135-unmasked.md).

**Finite check.** At 146675c with the role files, Python 3.14.4,
standard library, no randomness:
`python3 -B experiments/20261219-xio-direct/discovery-resume/check_reader.py`.
[Script](check_reader.py), [raw output](reader-results.json).
On three raw bits the script enumerates the affine space for
each pattern instead of using elimination. All 16 local Boolean
tables on two parents, six signal orders and eight guessed sets
gave 768 trials. Checking 20,736 settings gave exactly one
passing setting with the correct output at each of 6,144 points.
This tests the off-support convention and guessing procedure,
not the asymptotic graph argument.
