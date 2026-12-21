# Q179: a moving bank with an invariant private lift

Role 2 on 146675c with the direct drafts. [Checkpoint](private-bank-checkpoint.md),
[Q179](../private-spans.md), [right targeting](pivot-bank.md),
[Q167](../direct-cross.md), [plan](../plan.md).
**Constructive partial result.** I get a bank whose private
generators agree exactly after *any* of the T installations.
There is no equality condition on the two active error spaces
individually. The remaining condition concerns the component
of the change not routed by the bank. I do not have a general
layout annihilating that component in the common quotient.
No premise about alignment is used.

Target B for every fixed polynomial source bound: N=2^n, positive
n-wire NOT/CNOT/Toffoli words (distinct wires, unordered controls,
rightmost first), bounded poly(N) generation, same permutation
everywhere on every tape, same n wires and common public length
Theta(N^(1-eps)), constant eps>0. Compare all public data and the
whole words given both equivalent inputs even at unequal lengths,
for nonuniform poly(N) tests and poly(N) fresh calls with
negligible-in-N gap. Not a fixed-length uniform law.

## 1. One bank addressing every source row

Here is the scalar law. Use n/4<=h<=n-3,
T=2^floor(h/7), M=2^h/T, d=n^c for fixed integer c>=3,
l0=2 ceil(n^4/2), Z=2^l0, ell the largest odd integer at most
floor(l0/6), q=2^ell. Use q itself for Q179, not Z.
Take L=2^(n ceil(log2(log2(n+4)))), B=L^2, J=L^4.
An X-box means the integers [-X/2,X/2), independently entrywise.

Use Q167's fixed description tree and two tracks per row with
B-box input errors, depth parameter floor(n/ceil(log2(n+2))^6),
m0=(d+1)ell, and u0 common description width. Each public
M by b0 matrix Y_i, b0=2m0, consists of the output bits of
**both** tracks of row i, as in pivot-bank (P2). Only one
track per row is genuine in the real law, on a private fair
side. With its coefficient column k_i (entries canonical mod q,
zeros on the other side), actual bit table f_i and signed error
g_i,

    Y_i k_i = (q/2) f_i + g_i mod q,    ||g_i||<=L^3/2.         (A)

Norms on arrays are entrywise maxima. This is the Q167
propagation bound B(m0+1)^d1 with d1 log(m0+1)=o(n). All
g_i in an actual sampler are on selected known keys. In a
fully populated switch at i write v for the centered coefficient
change and E for new minus old error there, so

    Y_i v=E+q C,    ||E||<=L^3,   ||C||<=b0+1.                 (B)

Choose integer address maps Q_i:M->M and P_j:M->M, i,j<=T,
writing M for the dimension. They can depend on the public
track arrays and common answer table, but must be fixed through
a switch once those are fixed, and available without the
unselected key. For the bounds take the maximum absolute row
sum of all maps <=D=N^2. The printing condition below is
separate. Put w=T b0 and

    R=[Q_1 Y_1 | ... | Q_T Y_T].

Draw a uniform w-column a modulo q and an independent M-column
e of J-boxes. Form one bank

    b=[R a-e]_q.                                               (C)

No signed high lift of b is needed. It will be used in the
public columns only via the prescribed P_j b. There is no
requirement to compute e from the public table.

For requesting row j use the integer reading matrix and
selected coefficient column

    F_j=[Y_j | P_j R | P_j b],      l_j=(k_j ; a ; -1).

Public integer products are **not** reduced mod q for the span.
One may append more common public columns at their full price,
padding the displayed coefficients by zeros. Then

    F_j l_j = (q/2) f_j + g_j + P_j e mod q.                    (D)

To meet the small entry bound for Q179 replace the final
integer column P_j b by its signed binary expansion: one
column of signed bits for each bit of its absolute values,
with sign from the respective address. Replace the last
coefficient -1 by minus the corresponding powers of two.
This preserves all displayed products over the integers and
can only enlarge the public real span. Use this same
replacement in all preimages below. The other raw columns
have norm <=max(1,D^2).

## 2. A private vector that survives every switch

Supply, privately to the sampler for each j, the vector

    u_j = 2 P_j (e + sum_i Q_i g_i).                           (E)

This is a genuine small lift. Its witness under F_j before the
last-column expansion is

    (0 ; 2(a + k) ; -2),       k=(k_1; ... ; k_T).

Indeed 2 R k gives exactly twice the sum in (E) mod q, since
the unknown terms q Q_i f_i vanish. In particular it would be
incorrect to use just the error of the old side minus that of
a not-yet-installed side. The selected g_i suffice. The factor
2 loses no real dimension. Optionally add polynomially many
other images of this same invariant by including the respective
reading blocks and their witnesses. There is no reader access
to (E), k or a.

More generally, at row j let W_j be the real span of F_j,
(E) and any other agreed short generators with valid preimages.
Additional lists must use only data available during installation
and give the **same spaces** at the two ends of the coupling;
they need not have identical bases. With just (E), equality
will be proved, not required. Use Q179 Section 1 on F_j,l_j
with these lists. Release just its coefficient result for row j.
Use independent coins for the T applications given the inputs.
No bank responses other than the public reader ingredients are
released. In particular, if a table for all P_j b is synthesized
compactly, the untransformed b need not be printed.

**Coupling.** At a change i with the same two public genuine
tracks in both views, keep the maps fixed and set

    a_i'=a_i-v mod q,      e'=e-Q_i E,

where a_i is the block of a for row i. All other blocks stay
put. This preserves (C) by (B). The uniform translation is
free and the box translation costs at most

    M D L^3/J.                                                 (F)

In a coupling one can restrict to identical translated coins
on the common support and charge (F) for the discarded mass.
There is no correctness requirement on out-of-box translates.
Every (E) stays identical **over the integers**, including on
all other requesting rows: the two changes inside the parentheses
cancel. In particular this is a shared bank, not T lookups of
T independent M-columns. All public reading data stay fixed.

By contrast the selected error in (D) changes, at every j, by

    d_{ji} = (1_{j=i} I - P_j Q_i) E.                          (G)

Thus the exact additional target for this construction is

    d_{ji} in W_j   simultaneously for all j.                  (H)

Only the residual must be in the common space. The initial
g_j and g_j+P_j e need not be. No norm of a representation
in (H) is charged. In particular (E) itself is not a proof of
(H). Taking P_j=Q_i=I for every i,j cancels the designated
row exactly, but then all j!=i have change -E. They are part
of the same publication.

One further freedom is to choose e=r-sum_i Q_i g_i at the
outset, where r is any bounded M-column computed deterministically
from the publicly coupled inputs and shared independent coins.
Then (E) becomes 2 P_j r and the same translation holds **without**
(F). In the installation maps only the selected keys are used
to form e. The real output table is still (C); no independent
table of r needs to be emitted. This option is useful only
with a specified r and a read bound; take ||r||<=J here.
The law of r must couple across the change. In particular it
cannot be tailored in the real algorithm using the second
description or its opening.

## 3. Quantitative charges and a priced layout

Use max(E of Q179,H of Q179) <=H0=N^10 L^5; in this sentence
E of Q179 means the scalar norm bound, not the difference (B).
Indeed even the option with r has ||e||<=J+T D L^3, so (D),(E)
and the expanded integer columns all fit. Use no other private
generators unless they meet this same bound. Choose

    X=2^floor(ell/2),      zeta=2^(-n^2).

Then X>4 M H0 eventually. Every Q179 draw has read error at
most H0+2 M(X/2+M H0+H0)<q/8 on every tape by (179.1).
Apply the usual open interval (q/4,3q/4) in the canonical
lift. The Q179 common affine lattice comparison applies at
each j satisfying (H) on the paired coins: (D) supplies the
base witness, and all private lifts have the stated witnesses.
There is no need to give the reader a decomposition of (G)
or a bound on such a decomposition. In applying (179.3) one
must make the deterministic row and tie choices intrinsic to
the real space, as specified there.

Let p_i be the mass on which (H) fails at some j for the
paired generation at i (include failures of any additional
space agreement). Use the old-side draw before truncating
to the coupled box support. For a single scalar the whole
publication gap is at most

    sum_i [2 Ebox(u0 m0,B) + M D L^3/J + p_i
                              + T(4 M^2 H0/X+2 zeta)].         (I)

Drop the box charge in the option with r. Here Ebox is only
[tracks (1)](tracks.md): use the independent ordinary
d by R0 input mod Z, R0=(d+1)l0+4 n^2, uniform secret,
independent integer errors with mass proportional to
exp(-pi z^2/d^2) versus uniform responses, cost eta0 at the
enlarged nonuniform poly(N) size. The reduction and independent
box translation there give

    Ebox(k,B)=eta0 + k 2^(-2 n^2) + 10 R0 exp(-pi n^4/2)
                                      + k R0 d n^2/B.

At the two ordinary changes use the unselected arrays but no
secret or error of them in (A)-(E) or in the pivots. The
comparator may sample all other tracks, using the given two
descriptions, and all banks. Between the two changes both
selected candidates are genuine and the above coupling uses
both sets of coins. The fair assignment restores the correct
endpoints. Every displayed statistical term other than the p_i
is negligible even with the two T factors. The lemma does not
give an estimate of those p_i.

A concrete way to avoid charging T M for the projection banks
is the following. Write m=(x,y) with x one of T values and
y one of M/T values. Use

    (Q_i z)(x,y) = 1_{x=i} z(0,y),
    (P_j z)(x,y) = z(j,y).

All maps have row norm <=1. Then P_j Q_i=0 for j!=i, and
P_i Q_i=Pi where (Pi z)(x,y)=z(0,y). All **other** rows
therefore agree without any further hypothesis. Only the
centered address variation

    E(x,y)-E(0,y)                                              (J)

must be in W_i. In particular every change constant across x
at fixed y is handled exactly, even if its values in y are
arbitrary and no integers representing them in Y are known.
This is a routing check, not a sufficient model of general
propagation. In this example (E) can be included as stated;
the exact zero case of (J) does not require that extra lift.

The printing cost for these explicit P,Q can be checked
without treating arbitrary matrices as free operations.
P_j b is read from the single table b with address (j,y),
cost M poly(n) for all its bits. When selecting coefficients
of these bits charge T poly(n) more and use the short total
of this block separately. Among the blocks of P_j R only
block j is nonzero, and that block is Y_j at (0,y).
Both this block and Y_j at (x,y) can be evaluated inside
fixed row branches before selecting the result by a row test.
Each branch contains poly(n) arithmetic terms; each track bit
costs 2^o(n) by Q167 Section 4. The whole contribution is
T 2^o(n). All final interval tests are on poly(n) bits by
parallel products, sums and carries. Even if the zero-block
coefficients of the public samples are given to the comparison
separately their total length is T^2 poly(n). No uncharged
oracular map is used in this bound. Extra common directions
are allowed only with their actual column charges. In the
example the total fits 2^(6h/7+o(n)) and hence the common
padding 2^floor(7h/8) eventually.

For arbitrary P,Q, (I) alone is a publication statement, not
that price. In particular writing P_j b as T independent
M-tables, or charging a preprocessed T M bank of P_j R
entries just once per address, is not allowed. All work in
the example including the Q179 integer algorithms is bounded
poly(N) with finite fair draws. Keep Q167's fixed ties and
finite startup. The separate upper transfers would retain
xi0=1/8 and eps=1/9360 given both the price and negligible
(I) for the actual scalar family. A polynomial number of
fresh calls still costs that many hybrids with both sources
and the entire printed words.

## 4. First remaining step

The new fact is the simultaneous stationarity of the private
lift (E) for moving bank data and the exact off-row accounting
(G). The first unproved step is a compact realization with
negligible failure of (H) for unrestricted (B). For instance,
in the displayed routing, (J) is a difference of **propagated**
errors, not a difference of evaluated answer bits. Even if
the answers do not depend on x, the bound in (A) does not
prove (J) vanishes. If v is a pure modular kernel change,
E=0 and the bank move has zero box cost regardless of C.
For T=1 the routing example reduces to Pi=I and pays for the
whole address table; the saving above uses the specified
growing T. No conclusion for unrestricted B.
