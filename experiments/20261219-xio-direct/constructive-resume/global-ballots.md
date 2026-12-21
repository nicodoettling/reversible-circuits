# Global checkpoint: one quadratic vote and a change of erasure set

Role 2 on 146675c with direct drafts.
[Q235 audit](scale-split-audit.md), [Q236 audit](two-linear-laws-audit.md),
[line shares](line-shares.md), [Q228](../selector-keys.md).
**Partial construction, not a comparison theorem.** This handles
the record substitution at a common erasure set. The outstanding
change of that set is a whole-output issue. No new premise.

Use the same comparison B and base budgets as the Q235 audit.
In Global (Large) the group has l=T^2 slots with uniform K-bit
records a_j and Y_j=D a_j+N_j. The following also works for the
Long law of line shares. In Q235, N_j=e_j B_j+eta_j+zeta_j;
in that Long law use three independent iid rate-delta tables.
Real has all records, Delete zeroes one record with the
designation known, both have the same supplied answers. Work
over F2. Use the Q228 all-tape verification outside this call.

## 1. Generation

Use the T by T slot grid and the three partitions by first
coordinate, second coordinate, or sum modulo T. Every line
has T members and two different slots share at most one
line, even for composite T. Put U_L=sum_(k in L) Y_k,
one common group table for each of the 3T lines. At j
use its three lines L_t (t=0,1,2). Privately pre-add the
supplied records of the other members of each line to c_t
and take the affine ballots

    theta_t = U_(L_t) + D c_t.

In Real write R_t=sum_(k in L_t minus j) N_k on the
generated proof tapes. Thus theta_t=Y_j+R_t. The binary
majority F_j=sum_(t<u) theta_t theta_u satisfies

    F_j+Y_j=sum_(t<u) R_t R_u.

For j=i nothing in its ballots changes on deletion. For
j different from i sharing line t the whole change is

    F'_j+F_j=(D a_i)(theta_b+theta_c)
            =(D a_i)(R_b+R_c),       {t,b,c}={0,1,2}.

This follows by expanding the two terms containing theta_t;
the two other ballots are literally unchanged. No change
occurs if the slots share no line.

For all slots mark an address in E_R when any ballot at any
slot differs from that slot's given answer. In Delete form
E_D by the same comparisons but skip a ballot precisely if
its pre-addition included the deleted position. At i skip
none. This is just verification of available pre-added
ballots, not a computation of any omitted data or of any
private noise factor. E_D is a subset of E_R, and at every
address outside E_D at least two ballots at **every** slot
equal its Y_j in both calls. Thus both arrays of majorities
agree there, and in fact equal the requested answers.
The sets need not be printed.

## 2. A literal output, and where the equality stops

For each j retain the common affine constant
C_j=sum_(t<u) U_(L_t) U_(L_u). Lift the rest of F_j into
a supplied coefficient vector z_j on the dictionary B_j
of the K^2 ordered products D_s D_v and 3K products
U_(L_t) D_s. Specifically, the coefficient array on the
former is sum_(t<u) c_t tensor c_u; on the latter at t
it is sum_(u!=t) c_u. These are computations on records,
not fitted values obtained from a response. Here B_j means
this dictionary, not the earlier noise right factor.

For a set E project this vector along the kernel of B_j
restricted to addresses outside E onto the coordinates of
the first independent columns, in fixed order. Equivalently
subtract fixed kernel combinations to remove nonpivot
entries from the supplied vector. This is a binary linear
operation, defined even with an empty complement. Print
only the projected vectors and fixed public data D,U;
the reader adds C_j. Do not print unprojected ballots,
the chosen kernel basis, masks or skipped labels. The
printer is bounded poly(N) even on arbitrary supplied
answers. Use E_R in Real and E_D in Delete.

For fixed E equal to either E_D or E_R the restricted
images of both supplied vectors coincide, by Section 1.
Therefore their projections with this **same** E agree
literally at all entries, including any subsequently
rendered correction data. In particular the following
second arrow is paid with equality:

    Real vectors, E_R -> Real vectors, E_D -> Delete vectors, E_D.

The middle experiment is only on full proof tapes, not
an invocation of Real with a designation. The remaining
first arrow concerns only the projections, since the
dictionary and C_j are unchanged. The two restricted maps
can have different kernels. Equality off the larger set
does not by itself give equal projected vectors. No gap
bound on that first arrow is proved.

## 3. Utility and price

At each address in Q235, E_R requires at least one of the
d+2l possible noise hits; in Long use 3l. With d=l Rbase
<=T^3, delta=T^(-6), each rate is at most 3T^(-3) by
union bound. Thus E|E_R|<=3M/T^3, and probability of
more than M/(4T) sites is <=12/T^2, eventually below
1/(4096 C), C=2^100. No independence across addresses
is used. The projected read has errors only in E_R
in Real. No exceptional-case output is needed here; the
outer comparison uses shared canonical correction lists
and the actual clear versus designated dummy convention.
This is honest utility, not a bound on the first arrow.

The quadratic part costs poly(n)(K^2+K) global alternatives.
Compute the three separate D parities before multiplying
by the selected U bits. The three T-way line scans and
constant many copies for C_j cost poly(n) T group occurrences,
not T per dictionary entry. Thus all row fields, verification
and branches fit poly(n) M/T global, poly(n) T^2 per subbank
at Q235 sizes. The sparse mask is private in generation;
sparsity is used only for the utility estimate. This note
does not resolve the common-mask change or unrestricted B.
