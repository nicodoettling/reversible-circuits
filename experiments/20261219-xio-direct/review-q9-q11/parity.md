# A simulator-free parity amplifier for the Q46-Q47 transfer

20 December 2026. **Keep, proved reduction; weak algorithm open.**
[Checkpoint](parity-checkpoint.md). [December B](../plan.md), via
[Q45](../row-transfer.md), [Q46](../rectangular-transfer.md) and
[Q47](../redundant-frames.md) Sections 1-3. Rightmost acts first.
The construction below changes the frames and compares **all uses of
one vector together**, not an individual strong Q46 publication with
both its whole keys revealed. It gives the needed complete SC comparison
directly. The only generator input is Q46's ordinary binary comparison
at enlarged nonuniform size. The weak problem below is a construction
target, not another assumption.

**Result.** An inverse-polynomial **computational** gap in n, not N,
suffices at a masked bit transfer, with no simulator, and no direct
product assumption. The price is uniformity in the inactive data, and
small inverse-polynomial ordinary bit error. A second version uses the
same parity proof with a constant comparison gap for the entire
independently sampled group defined below. Neither comparison is
proved here for an actual short issuer.

## 1. The local task

Use N=2^n, n/4<=h<=n-3, b=floor(h/2), J=2^b, I=2^(h-b),
d=50, T=2^o(n), and

    P = n ceil(log_2(n+2)),   w=d+P,   m=1+b+binom(b,2).

A scalar X is H(s)+a W over F2 with ordinary independent uniform seed
s, mode bit a, and public J-bit column W. Use Q46's generator truncated
to J bits and write eta for its gap to uniform. A *switch by D* uses
independent uniform s,t,a and

    W=H(s)+H(t)+D,     (s,a) -> (t,1-a).

It adds the prescribed J-bit string D, including when a=1. All
switched scalars in a local comparison use independent draws. Different
occurrences of one scalar in the global proof use the **same** draw.

For a fixed public squarefree monomial q(j) of degree <=2, one private
bit z, independent scalars X,Y and a constant number of mask scalars
Z_e, the bit to issue is

    z q(j) X(j) Y(j) + sum_e Z_e(j).                            (P1)

At most 8(d-1) masks suffice (eight with the restriction below).
Use fresh coins, total fixed padded five-state programs, bounded
poly(N) generation, and J^(1-gamma) poly(n) letters for fixed
gamma>0 as in Q46. Controls are j, these public columns at j and
Q46's fixed generator controls. Read the bit as in Q47.

The only comparisons needed are the following, with one or two of the
masks switched. Prescribe their two offsets (or one) to sum to the
change in the first term:

* switch X by D with z,Y fixed: mask offsets sum to z q D Y;
* switch Y by D with z,X fixed: sum to z q X D;
* change z to z' with X,Y fixed: sum to (z+z') q X Y.

Allow z'=z and zero offsets. Compare the entire program, supplying
all local public data, both keys for every switched scalar, all
unchanged keys, both coefficients and offsets. The actual issuer
gets only its own spelling, not the switch witnesses. The requested
gap is uniform over the fixed inactive data and prescriptions used in
Section 3, averaged over the newly switched scalars and issuer coins.
One can ask for all fixed prescriptions satisfying the displayed rules;
the proof only uses its explicit family. The fresh switched draws need
not satisfy a pointwise guarantee.

For every fixed nonuniform poly(N) size, sufficient rates eventually are

    beta <= 1/(8 w d m P^2),      p <= 1/(2000 d^2 m P^3),        (P2)

where p bounds ordinary error for each fixed j,q,z and port type,
averaged over ordinary scalars and coins. Both allowances have order
n^(-5) log^(-3)(n+2) up to constants. These are different laws: no
accuracy under programmed columns and no comparison based on reading
one address. In particular a sufficiently small o(n^(-6)) rate in
each suffices. Section 5 gives a price trade removing m.

## 2. A parity lemma with computational loss

Fix common advice C of polynomial length in N. Independently for
r=1,...,P, choose a fair selector e_r and sample a record L_r from
an efficiently samplable law Q_(r,e_r) given C. Suppose for this C
the gap for a single record between the two laws is <=1/2 at the
sizes below. Then the two record tuples conditioned on opposite
parities of e have negligible-in-N gap for P=omega(n). No selector
is supplied. The result is uniform if the input bounds are uniform.

Here is the size detail. For a final Boolean test use its signed
version F=2 test-1. The difference of conditional acceptance
probabilities is

    E[F(L) product_r (-1)^e_r].

Bound the absolute signed suffix expectation of length t uniformly
over every **fixed prefix record string**, without prefix signs.
Take A_0=1. For the next record x let G(x) be the expectation of F
times just the remaining t-1 signs. Inductively |G(x)|<=A_(t-1).
Estimate G by averaging L independent ordinary suffix draws with
their signs and the fixed prefix and x. Expected absolute error is
<=1/sqrt(L) by variance. Clip the estimate to [-A_(t-1),A_(t-1)].
Its expectation, divided by A_(t-1), is a signed test in [-1,1]
of x. The absolute correlation with the fair current sign is <=1/2
by the single-record comparison. For exact arithmetic one may
average deterministic threshold tests of this bounded signed value,
fixing the extra tapes by averaging. Hence one can take

    A_t = A_(t-1)/2 + 1/sqrt(L),    A_P <= 2^(-P)+2/sqrt(L).

For each fixed c take L=N^(2c) (integer c). Sizes allow L copies of
the **original** test and the suffix samplers, plus polynomial
arithmetic and fixed C and prefix advice. There is no recursive
test-size blowup: G is estimated directly, not by calling the
inductive comparison. All these are fixed polynomial sizes in N.
Varying c proves negligibility, including after any fixed polynomial
loss. This is not a rule for multiplying a computational advantage
when conditional laws are unavailable or the records are dependent.

## 3. A fixed layout for independent switches

Use the two-panel Q47 construction, with public columns shared across
I rows. Each coordinate of each vector is now the XOR of P independent
scalars. In each bit publication u^T B v, **independently per
publication**, write every entry of B in the m monomials (possible
on its support of at most two address bits). Split each coefficient
as P uniform bits subject only to its XOR. Write

    C_ij,t = sum_q z_ijqt q,                sum_t C_ij,t = B_ij .

Here i,j are matrix indices; suppress the column address. Make
d^2 m P^3 cells, one per (i,j,q,l,t,k), with unmasked value

    u_i,l z_ijqt q v_j,k .

We give each cell additional masks in (P1) by the following fixed
graph on cells. Each graph edge has one independent scalar used
at both ends. Its public column is shared across compiler rows at
that location, its key fresh per row. The XOR of all cell bits is
exactly u^T B v on every tape because the edge contributions cancel.

For **every** ordered pair a!=b of coordinate indices install the
following right paths. For each fixed i,l,r join the following cells
in a fixed path through all of them:

    column a,  k=r,  all q,t;
    column b,  t=r,  all q,k.                                   (P3)

Also install the transposed left paths, exchanging u and v, i and j,
l and k, transposing the coefficient array. Paths of different
types get separate edges even if their endpoints coincide. For
one direction and ordered pair they are disjoint. A cell participates
in at most 2(d-1) right and 2(d-1) left paths, with degree <=2
on each. These are public incidences, not choices based on the move.

Consider a right change by g=I+c E_ab, where c is a literal or 1,
v -> g v and B -> B g. Take a selector e_r per r, shared across
every affected use of v. Under e_r=1 switch scalar v_a,r by
c v_b (the **full** unchanged coordinate). In each incident right
publication change

    C_ib,r -> C_ib,r + c B_ia .

Use the actual ANF coefficients of c B_ia; this has degree <=2
since the union of the supports has size <=2. Do not multiply
the individual degree-two shares by c to obtain new coefficients.
The other shares stay put. Left uses of that same vector have
u -> g u and B -> g^T B in the left notation; apply exactly the
transposed recipe. In Q46's left rule the actual vector map is
the inverse transpose of the private transvection, so this is
the right order also for g_private -> I.

On (P3) the two families' changes in the unmasked cell bits each
sum to u_i,l B_ia c v_b. Thus their combined XOR is zero. For
each edge of that path switch its mask by the XOR of the unmasked
changes up to that edge in path order. Both incident offsets at
a cell sum to its change, with one offset at an endpoint. This
preserves **each** (P1) bit. Crucially, every offset is computed
from unchanged v_b shares, the unchanged u, the column-a coefficient
shares and the move. No offset uses a switched scalar seed or mode,
nor does it depend on another selector. This includes the column-b
cells whose coefficient change, not coefficient value, matters.
The left verification is the same after transposition.

## 4. Full context under one vector change

As in Q46 Section 3 first change the columns of X at the moving
boundary, including their C uses, then the rows of Y. Restore
ordinary public data after each individual vector. For one such
vector there are <=2w incident bit publications, with private
slot changes as above. Intermediate slots may differ by entry.
No other vector is programmed simultaneously.

Fix any selector string e. Generate old coefficient splittings; use
the modifications of Section 3 only at e_r=1. Program **all** P
active vector scalar columns and all active path mask columns with
independent pairs of keys as in Section 1, using the old or the new
key according to e_r. All other compiler rows use the very same
public columns with their own ordinary keys. Put

    H0 = 4 w d m P^2,            K0 = P (1+H0).

There are <=H0 affected cells per r (2 m P per path, dP paths
per publication) and <=K0 programmed columns. This programmed
law is within K0 eta computational gap of the ordinary layout for
parity(e). Indeed replace the unused seed expansion at each
programmed column by uniform. Its seed is not needed anywhere:
all offsets use only inactive data. Conditional on the retained
key and the offsets the resulting W is uniform, and the retained
key is ordinary. Other rows are regenerated using that W. With
ordinary W's, the translation of the column-b coefficient shares
is a bijection from splittings of the original coefficient to
splittings of its parity-modified value, given the unchanged
column-a shares. This holds independently in all affected
publications. Thus *any* fixed e of either parity gives that
parity's endpoint, up to the stated generator costs. Average over
each parity. The unused seeds are never needed in this endpoint
comparison; they are used only below in a separate argument.

For comparing the two programmed parity mixtures, first fix C:
all base coefficient splittings, inactive data, layouts and move,
and any other common randomness independent of the switched draws.
Do **not** condition on programmed columns, active old seeds or
active new seeds. Record r consists of its independent switch
draws (including both labeled keys and the resulting public
columns) and its <=H0 affected cell programs according to e_r.
The selector itself, the selected spelling and publisher tapes
are not additional fields. Conditional on C these records are
independent before parity conditioning. A switched key occurs
only in its assigned group in the changing row. Inactive masks
shared between groups are already fixed. All unaffected cells,
other rows using the programmed public columns, and the entire
packing can be generated by a common test on the records and C.
In particular no selected active key is needed for a clear outer
evaluation: the moving vector is internal.

For one record, telescope its cell publications individually.
Each local comparison supplies both changing keys, so all other
calls using those scalars can use their prescribed old or new
spelling with fresh tapes. The remaining switch draws are
independent given C; path offsets do not need any of those draws.
The record gap is <=H0 beta<=1/2 by (P2). Apply Section 2 for
each C, then average C back. This gives per vector gap

    2 K0 eta + 2^(-P) + 2 N^(-c)

at the enlarged sizes for arbitrary fixed integer c. Alternatively
one may construct the **record** comparison directly at gap 1/2
uniformly in C, without (P2)'s individual comparison. A merely
averaged record bound over common inactive data does not suffice.

## 5. Accuracy, cost and scope

Ordinarily each cell uses independent scalar inputs and masks
within that cell. At any fixed address a union bound gives bit
error <=d^2 m P^3 p<=1/2000 after XOR. Q47's cyclic matchings
still consist of disjoint independent data within a matrix; all
private splittings and mask banks are independent between bit
publications. For the frame types replace just one summand per
coordinate by uniform at cost <=dw eta per frame, then use Q47's
binomial bounds. With w=d+P=omega(n) both fixed-exponent tails
are negligible in N even after the union over I,J,T. Use exact
outer evaluations by XOR of the ordinary short seed lookups.
For raw erroneous products first use Q47's constant-copy reading
construction on each cell. Only the two ordinary endpoints are
charged for verification and fallback.

There are O(IT w^2 d^2 m P^3) issuances. Their public controls
and masks are fixed by indices, shared over I, and paid by
Q45's separate row and column flags. Poly(n) extra cells and
balanced XOR add O(log n) depth above the leaves. With Q47's
decoder and k=2^floor(b/2), the log length before padding is

    h - min(gamma,1/2) b + o(n).

All generation, comparisons, advice and fresh-call enlargements
fit poly(N) for each fixed c. Multiply the vector bound by
<=2w times the 2^(h+o(n)) path length, add the two ordinary
failure charges, and telescope fresh calls. The signed suffix
estimation occurs only in the proof, not in issued lengths.

**Two trades.** One can omit the monomial expansion inside a cell
and use a private arbitrary degree-two coefficient C_ij,t instead
of z q, with the corresponding coefficient shift. All factors m
then disappear in (P2) and the counts. Separately, eight mask ports
suffice by restricting Q35's elementary steps to the directed
coordinate cycle. Any elementary addition is a fixed word of
cycle additions: along a simple directed path use
[I+x E_ab,I+E_bc]=I+x E_ac for distinct vertices, placing any
literal on one edge. The two-literal construction of Q35 first
reduces to single-literal factors, then use this expansion.
Use Q35's bounded-fragment derivation with those expansions,
including cycle-only blank transport. The increase is constant
at fixed d, and the path only uses the same two positions.
Install right paths for cycle pairs and left paths for reversed
cycle pairs; each cell is on at most two in either direction.

**First unresolved step.** Construct (P1) meeting (P2), or the
joint record alternative, at the power saving. The trivial full
table violates the length requirement. An ordinary short formula
does not supply the comparison. The proof removes the need for
a table simulator and for negligible local privacy, not the need
to establish positive local privacy with the inactive context
retained. The independent array and outer inputs for B remain.
