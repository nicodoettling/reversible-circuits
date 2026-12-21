# Keep the coins: one common scalar times second differences

21 December 2026 on 146675c with direct drafts.
[Checkpoint](collision-rotation-checkpoint.md),
[previous coupling](collision-space.md), [Q237](../one-block-law.md).
**Unconditional forward identity and bounded partial issuer.
The whole change in (R6) is unresolved.** This is the earlier
linear branch, separate from [terminal unification](terminal-frame.md).
No search for a private input, noise, or missing label. The
[B contract](../plan.md), including exact all-tape correctness
and complete-word comparisons on all equivalent spellings,
is unchanged. No additional premise.

## 1. Two sets of directions

Use the Q237 one-block law with H addresses, public J of width
a and l=T^2 slots. Write Lc=Jc and Z_i=Lc_i+N_i. The parity
of q independent rate-delta noises at a cell has probability
nu=(1-(1-2 delta)^q)/2<=q delta of one, independently for
distinct cells and labels. These N_i are notation for proof
tapes only. Use the Q237 long and short parameters respectively
with

    (d,s)=(2,2) or (64,8).

Use 2d-1 primary slopes and 2s-1 additional slopes, all
distinct consecutive nonnegative integers. As in (C1) use
the T by T slot labels, lines b+z c=constant in integer
coordinates (c,b), and the common controls U_B=sum_(k in B) Z_k.
At each j let V_ja be the (C1) vote on its primary line a:

    U_B + L sum_(k in B minus j) c_k.                           (R1)

Use the same formula on additional lines. On genuine records
the off-center summands left over from (R1) are just the
noises on those other labels. Each slot is off center on
at most one line of a given fan. Write F_j for majority of
the primary fan and Q_i for majority of the additional fan
at i. Even in Delete the additional vote at i never needs
the missing coefficient. It is an alternate **answer vote**,
not a proposed private record.

On 2d-1 Boolean variables the majority equals e_d, the
elementary symmetric polynomial of degree d. Indeed at
weight m it equals the coefficient of X^d in (1+X)^m mod
two. Splitting the exponent into binary digits and using
(1+X)^(2^k)=1+X^(2^k) gives the d-bit of m, since d is
a power of two. Use the same rule for s. Let

    H_b(V)=e_(d-1)(V except b),
    K_ab(V)=e_(d-2)(V except a,b),             a!=b.            (R2)

H_b is the tie indicator on the other 2d-2 votes. K_ab
indicates weight d-2 or d-1 on the remaining 2d-3, by
toggling one of the inputs to that tie. In particular it
is one identically for d=2. The subscripts a,b on votes
are slope indices, not dictionary width.

## 2. Coupled whole arrays

Draw independent uniform panel vectors R_jb of dictionary
width, one per output j and primary direction b. Real
uses the one table per output

    P_j=F_j+sum_b H_b(V_j) L R_jb.                             (R3)

In Delete let i be the designated slot. Compute the votes
with its coefficient replaced by zero. At i and at every
j sharing no primary line with i use (R3) unchanged. At
the other j the raw fan V'_j differs from V_j only in
direction a=a(j) through i. Use

    P'_j=F(V'_j)+sum_b H_b(V'_j+Q_i unit_a) L R'_jb.           (R4)

Here unit_a is the coordinate indicator among the votes.
In particular Q_i is used only in the multipliers, **not**
in the center. All the R' have the same product law as R.
All these definitions are bounded on arbitrary supplied Z_i.

On a full comparison tape translate just R'_ja=R_ja+c_i for
each affected j; keep every other mask. This is a joint
bijection on the coins, conditional on the entire input.
Now V'_j=V_j+(L c_i) unit_a. The center difference is
(L c_i)H_a(V_j), canceled by the translated coin since
H_a ignores that vote. By the second difference (R2),

    P'_j+P_j=D_i sum_(b!=a) K_ab(V_j) L R_jb,
    D_i=L c_i+Q_i.                                             (R5)

Elsewhere the difference is zero. In contrast to (C5), no
independent masks are dropped. In contrast to the full extra
bucket of (C8), this common multiplier is supported only on
the union of the **one** noise N_i and errors of an answer
vote at i. No fresh draws of D_i, R_jb or shifted terms in
the difference are allowed.

Let A be the public expression normalization below. It is
the same deterministic map at both calls. The remaining
one-block comparison is exactly

    A(P)    versus    A(P + D_i B_i(R)),                       (R6)

on **honest** inputs with the original full proof tape
retained, where B_i(R) is the displayed sum in (R5) on
affected outputs and zero elsewhere. This includes the
covariance with P, not an independent mask insertion. For
d=2 the sum at each affected j uses only the other two
independent linear coins. Neither side prints its coin
translations or which intermediate formula was used.

## 3. Fixed physical layout

One subtlety in the checkpoint: the O(T) possible i near
one j do **not** make O(T) independently indexed secondary
scans affordable. The following forward normalization uses
just a constant number of scans, with no requirement that
the same i be encoded at all rows.

Use the dictionary bits and all named U controls as formal
Boolean variables. Keep primary controls at j and any
2s-1 extra control positions. By (R2)-(R4), each expression
uses at most this many secondary variables and has panel
degree <=d-1+s (the term with Q_i occurs at most once).
This is 3 in long and 71 in short. Use as ambient basis
all corresponding formal monomials, over all allowed
secondary choices with fixed ordering and degree caps.
This private ambient list need not be printed. It has
polynomial size in N since the degrees and counts are fixed.

Compute once the kernel of evaluation of this basis on
the actual rows of the **public** J and U. For the supplied
expanded expression take its coset modulo this kernel. Try
each subset of at most 2s-1 named additional controls in
fixed order. In that coset set to zero all coefficients
using any other additional control. This is linear algebra
on the *given expression* and the public kernel only. A
choice exists by the occurrence bound. In the first feasible
choice take the lexicographically least remaining coefficient
list, by trying bits in order with the same linear constraints.
Pad choices and list to the fixed schedule. This is a change
of presentation only, with no use of desired values Z_j as
targets, no equations for a private input, and no search for
absent data. Two equal output functions have the same coset
and identical entire normalized fields. Conversely the
fields determine the read. The proof-side A in (R6) can
always start with the actual expansions (R3) and (R4)
under (R5); a fixed dummy makes it total outside this domain.

For each fixed formal control pattern evaluate the parity
of the indicated panel monomials with the issued coefficients
before multiplying by the control product. Each of the
O_(d,s)(1) named control positions uses one scan over its
bank of O_(d,s)(T) full tables with the issued row selector
bits. The selectors are part of A. This is poly(n) T group
occurrences and at most

    poly(n) O_(d,s)((1+a)^(d-1+s) + T)

first-kind operations. All products have fixed depth over
parities. Long uses a<=2^(b/4+1), short 1+a<=T^13 so
13*71=923<1023. Both fit Q237 Section 5 with the stated
grouping. The column counts in the private computation
are not decoder accesses.

## 4. Quantitative geometry on the specified iid law

At a fixed output and cell the off-center primary votes
have independent error indicators with probability at
most T nu. Thus the chance F is wrong or any H_b is one
is <=binom(2d-1,d-1)(T nu)^(d-1)=p0. Every Real error
is contained in this event, independently across cells
for the **event**, without conditioning on issued masks.
With m=floor(H/(4T))+1 the probability of designated
overflow is <=binom(H,m) p0^m <=(4 exp(1) T p0)^m.
This meets both Q237 utility budgets eventually, even
the inverse-polynomial-in-H short one.

In long, at a fixed cell a change anywhere in (R5) requires
D_i=1, probability <=nu+3(T nu)^2=O(T^(-6)).
There is **no factor T** here. In short, for a given affected
j and b!=a, K_ab=1 requires at least 62 wrong off-center
primary votes on lines avoiding i. The contribution with
N_i=1 is therefore <=O(1) nu (T nu)^62. For the other
contribution Q_i must be wrong, requiring 8 erroneous
additional votes. These two collections of lines need
not be independent. Choose the 62 and 8 lines, then a
nonzero off-center slot on each. Repeated witnesses across
the two families form a matching since lines within each
fan are disjoint off center. Each matched pair has at most
one possible common slot, by distinct slopes. With h matches
the contribution is at most

    O(1) T^(70-2h) nu^(70-h) <= poly(n) T^(-350+4h).

Here 0<=h<=8, and the number of choices of lines and
matchings is constant. This is <=poly(n) T^(-318)
before the sum over j. The N_i term is <=poly(n) T^(-316).
There are O(T) affected outputs with a constant number of
directions each, giving <=poly(n) T^(-315) per address
for the union over the **entire** array. All eligible
addresses are dominated by iid row indicators with the
stated probabilities since the necessary events depend
only on the independent noise rows. In particular if
p1 denotes either bound then the chance of at least m'
eligible addresses is <=binom(H,m') p1^m' for 1<=m'<=H.

**First gap.** These bounds do not make H p1 small. They
cannot be substituted for an estimate of (R6) on whole
publications. The coupling isolates a single common
multiplier and proves the full utility and price, but
does not give the requisite law of (R6) at either size.
