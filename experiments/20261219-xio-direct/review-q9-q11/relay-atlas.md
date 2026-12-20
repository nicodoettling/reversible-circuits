# Removing internal record tables: sparse interfaces for a chain

20 December 2026. **Proved transfer, one synthesis step open.**
[December B](../plan.md), N=2^n, any fixed polynomial bound s on
positive same-wire NOT/CNOT/Toffoli words (distinct wires inside a
gate, unordered controls), rightmost acts first. The input to the
construction below is just the N known records (x,P(x)). The goal is
identical complete deterministic words across spellings, not uniform
sampling in a fiber. No cryptographic or external input.

The change from [sweep-parity](sweep-parity.md) is to ask for no
low-degree relation at all between the global ends. Only a small
set of named records is used at any internal cut. The sets at
different cuts need not coincide. There is an unconditional
existence statement for **every** short word, with polynomially
many entries in these small tables; there is not yet a table-only
method to choose them for every endpoint.

## 1. Sparse atlas and its deterministic renderer

Fix degree L>=2 and even R>=2. Write C for the dimension of all
squarefree polynomials of degree <=L in 2n bits. A proposal is an
ordered chain of T+1 sites and, for each edge i, a set S_i of
original record indices. At site j take the union of incident index
sets. On this union give just a binary subspace of table columns
of dimension n+1 containing 1. At the ends use the input and output
coordinate spaces respectively, with their actual ordered coordinates.
For internal sites choose one fixed basis modulo 1 with fixed lifts
by elimination on the **union**, and read these n bits as labels.
Equivalently one can give n-bit labels in an arbitrary affine basis
per site. No basis matching on disjoint sample sets is inferred:
the one space on the union already links them.

For each edge, take the evaluation matrix of the C monomials on
its sampled label pairs. Keep all pairs in the 2n-cube whose
monomial row is in this row span. This is just a table scan. Require
the resulting list to be the graph of a bijection f_i of n-bit
labels. Require that the composition in chain order equal P on
the given table. Require the graph condition of sweep-parity
Section 1 at R,D=L in both directions on each such list, tested
as there by elimination and enumeration. These are finite,
deterministic checks. In particular there is no generic task of
solving a constraint system on an unprinted trajectory. Even the
labels of unsampled points need not agree with anything in the
original spelling.

Allow a deterministic poly(N,s) list of proposals from the table;
take the first passing one. Order **within** a proposal matters.
There is no assertion that arbitrarily reconnecting unordered
edges using only their samples preserves the endpoint.

**Why sampling works.** Suppose for the existence proof there are
arbitrary bijective labels Z_j on the records, Z_0=x, Z_T=P(x),
whose restrictions supply the spaces. Suppose each adjacent
pair graph is cut out by equations of total degree <=L and meets
the sweep condition. Require at each edge only that its sampled
monomial rows span the full edge's monomial rows. Then the scan
returns exactly that graph: it contains all genuine pairs, and
any other pair violates some vanishing equation in the kernel.
Each incident sample even forces full affine rank on its side.
All these statements survive the compiler's changes of basis:
affine substitution on either side preserves degree in both
directions, and on the fewer-label side preserves the polar rank
of a pure quadratic and introduces no higher terms there.
The changes telescope because a single basis is used at each
site. Hence this proposal passes. A basis of rows needs <=C
records per edge, independently chosen. This sufficient condition
is not part of the algorithm; in particular full edge tables are
not needed to decide whether to accept a proposal.

## 2. Universal existence and a smaller sample version

For every spelling, use intermediate register values only as
existence witnesses. One gate per edge gives L=2,R=2 in both
directions, with <=1+s sites, even with arbitrary invertible
affine recoding at each site. Thus O(n^2) sampled records per
edge suffice. Include a holding edge for an empty word. This is
not an instruction to choose the proposal by reading the spelling.

There is considerably more freedom. Group up to a fixed number
a of Toffolis per edge with unrestricted affine gates. At every
site independently recode by any bijection whose coordinates
and inverse coordinates have degree <=c, c fixed. Each edge and
its inverse have degree <=d=c^2(a+1): in a multilinear monomial
substitution of a Toffoli can raise degree by at most one before
the two recodings. The graph equations y_j=f_j(x) have **zero**
pure y quadratic part, and conversely. Use L=max(2,d). This permits
labels involving arbitrary nonlinear combinations of the actual
register and does not specify those combinations to the compiler.
Alternatively one edge may be a whole long sweep of Section 1 of
sweep-parity with affine recodings, with L=2.

For the bounded-degree-map version the samples need only span
degree <=d **on each side separately**. Use the corresponding
renderer: interpolate the opposite bits in this dictionary on
the sampled labels, in each direction, requiring full column rank
and consistency. Evaluate on all labels, check mutual inverses
and the final product. Uniqueness of the interpolants proves this
variant. One may use different record sets for the two readings
by taking their union. This version does not require the mixed
monomial spanning property.

In particular, for a fixed witnessing chain, even a common
independent uniform sample of

    ceil(2^d [ H + log(2T) + n^2 ]),   H=sum_(j<=d) binom(n,j),

records with replacement works in the latter version except
with probability <=exp(-n^2), using natural log in this display.
Indeed a nonzero polynomial of degree <=d is one on at least
2^(-d) of the cube: choose a highest degree term and vary its
variables with everything else fixed; the term survives, so
some assignment works. Each site's labels are uniform for one
uniform record. Union bound over <=2T sites/sides and <2^H
nonzero polynomials; no independence across sites is required.
Duplicate sampled records can be dropped. This observation removes
the need for specially chosen record indices, **not** the need to
supply the compatible column spaces. A comparison proof must use
the same table-only rule on equal endpoints.

**Alternative: inaccurate full columns.** In the bounded-degree-map
version one can replace sparse exact data by full tables of arbitrary
n-bit names at each site, with an unknown fraction <=eta=2^(-d-5)
of incorrect tuples per site relative to the witnessing recodings.
At the outside ends use exact names. For an edge tabulate a tentative
map by taking the first record at each left name and its supplied
right name, filling empty entries with zero. At most 2 eta N records
have either name wrong. Good records supply distinct left names;
each bad record can spoil at most one more entry by taking precedence.
Thus at most 4 eta N entries differ from the true local map.

At each label z take the majority tuple of the following fixed
expressions over all d+1 direction vectors in the label cube:

    XOR over nonempty S subset [d+1] of tentative(z + sum_(i in S) v_i).

On the exact table each expression gives f_i(z): summing a degree
<=d polynomial over d+1 binary selectors gives zero, even for
dependent directions. For uniform independent directions each
nonempty subset shift individually is uniform. Thus a fraction
at most (2^(d+1)-1) 4 eta < 1/2 of expressions touches any erroneous
entry. The full majority is exact, with poly(N) work for fixed d.
Check the result and its inverse by table operations as above.
This only processes supplied record names, needs no error locations,
and does not compound the error over the chain. Producing such
ordered noisy names from the endpoint alone is another sufficient
version of the open lemma.

## 3. Printing without an even-edge assumption

One must not apply the even-permutation conclusion to every f_i:
a table-only change of labels can be odd. Use the construction of
sweep-parity through its parity queries, isolation and routing,
stopping **before** the final parity-dependent sparse repair.
Equivalently, for each odd edge use a single fixed transposition
on its output cube to make it even, with the following bookkeeping.

Let J exchange labels 0 and 1 and fix the rest. Starting with
p_0=0 set p_(i+1)=p_i XOR signbit(f_i), where signbit is 1 for
odd, indexing edges from zero. Compile the even permutation

    J^p_(i+1) f_i J^p_i .

Since n>=4 eventually, every source gate is even and p_T=0.
The product is P, with no physical implementation of J alone.
To justify using the unmodified sweep estimates for these even
edges, their graphs differ from the original graphs by deleting
and inserting at most four records each. Run the chart choice
on the **modified** true graph, attaching the old spaces W to
common records and zero space to insertions. The incidence
estimate of sweep-parity Section 4 is unchanged. For the parity
queries use the old graph enumeration, reject the deleted records
by literal comparisons, correct skipped common records exactly
as there, and add each insertion by direct address and filter
tests. Thus all parities before isolation are those of the new
graph, including at the end sorts. Apply the usual even residual
correction of Q23/Q22 on each modified edge. This latter method
is the one used here; it does not presume odd edges are legal
words or that the modified graphs satisfy the polynomial tests.

Let chi=1/[10^6(R+1)^2], epsilon=chi/200. Each edge costs at
most 2^floor((1-epsilon)n) eventually, with bounded poly(N,s)
work per edge. Allow T<=2^floor(epsilon n/4), which includes all
fixed polynomial lengths eventually. Concatenate and pad once
to 2^floor((1-epsilon/2)n); the slack absorbs the finite padding
identities of Q22. Same n wires; edge labels are compiler tables,
not ancillas. Verify the total word and use Q22 finite conventions
and correct padded fallback on failure. On a passing endpoint all
steps use the table only. The output comparison gap is zero there.

## 4. One missing synthesis lemma, and a limitation

**Open sparse-interface lemma.** Given the full ordered endpoint
records of any permutation promised a length <=s spelling, print
in deterministic poly(N,s) work a poly(N,s) list containing one
passing sparse atlas of Section 1 with L=R=2 and <=C records per
edge (or use the bounded-degree-map variant at fixed d with its
sample allowance). The length cap of Section 3 applies. No
particular witness, hidden order of gates, coordinates off the
samples or true trajectory is prescribed. A positive construction
would suffice for unrestricted December B by the proved renderer.

The reduction removes the cost of representing every internal
column on N points, and the requirement to identify low-degree
equations of the full endpoint graph. It does **not** make the
remaining choice automatic. In the bounded-degree variant the
samples determine whole local polynomial maps; they are short
but informative. Enumerating all subspaces on polynomially many
sample rows is not charged as poly(N,s). Nor is the existence
of a small sample a way to make its contents independent of the
source. No such general selection is claimed.
