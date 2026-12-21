# Cross masks: review and a forward one-column reduction

Role 2, 21 December 2026 on 146675c with the direct drafts.
[Q166](../cross-masks.md), [Q165](../one-relation.md),
[Q164](../rank-shift.md), [live factors](live-factors.md),
[contract](../plan.md). **Partial.** Sections 1-3 of Q166
check out at their stated reduction scope. Below I also give
a forward construction removing the whole address side from
a sufficient comparison, including how to use it for the
*original* joint fields. This is a proof obligation, not
another input. I have a constructive instantiation with an
ordinary generator and a simpler unconditional instance, both
at excessive price, not a compact proof.

The objective remains B: each fixed polynomial source bound,
N=2^n, positive n-wire NOT/CNOT/Toffoli words (distinct
wires, unordered controls, rightmost gate first), exact same
permutation every tape, same n wires, bounded poly(N)
generation, common public length Theta(N^(1-eps)), constant
eps>0. Compare all public data and complete words given both
equivalent spellings including unequal lengths, nonuniform
poly(N) tests and poly(N) fresh calls, negligible gap in N.

## 1. Review of Q166 Sections 1-3

Keep the notation and dimensions there: a=d0 l0, b'=a,
d0=n^c for fixed integer c>=3, l0=2 ceil(n^4/2), Z=2^l0,
ell the largest odd <=floor(l0/6), q=2^ell, S=Z/q,
B=2^(n^2), J=2^floor(ell/2), Jhi=q^3, Jn=2^floor(11 ell/2).
In particular S is *at least* q^5 and less than 4096 q^5.
X-box below means the independent fair integer interval
[-X/2,X/2). At n/4<=h<=n-3 use b=ceil(h/2),
T=2^floor(b/65536), M=2^(b+o(n)), W=2^floor(b/64),
m=M/W^2, d1=R2+2n^2, w=2mW(T+1)d1(d0+1)+2k_b+1
with k_b=2^(2 floor(b/12)). The one-packet normalization,
not the balanced lists, gives the sign in (165.3), checked
in [live factors Section 1](live-factors.md).

**Section 1.** With V:T by a, R:b' by M, A:a by b',
both C:T by b' and D0:a by M have the indicated shapes.
The designated shift is in column 1 of C. For a fixed row
permutation permute V,C,F, not R,A,N0 or D0. This preserves
the joint law with the corresponding changed designation.
It justifies worst-case fixed i with the permutation paid
inside the enlarged test. It does not choose i after seeing
the comparison coins. No independence of C and D0 given
V,R is needed or asserted.

**Section 2.** Let e_i,e_1 be the relevant unit columns.
For either value j, before taking the interval test,

    L Y^tr - C O - V K
      = S H Y^tr + rho Y^tr - C R + V (A R - N0)
      = S H Y^tr + rho Y^tr - F R - V N0 + j S e_i R[1,:].

In particular the sign of the N0 term is negative. With the
two independent parts R=r+q t, the F term uses their *sum*
in the ordinary integer bound B(J+q Jhi), but the last term
uses only r, since S q t vanishes exactly. The total error
relative to the desired Z/2 bit is therefore at most

    S(T+1)d1 B^2 + w q^5 + b' B(J+q Jhi) + a Jn + j S J.

Each summand is o(Z) uniformly; the last uses J/q<q^(-1/2).
In particular the strict Z/8 margin holds eventually, even
for the helper expression evaluated on an arbitrary supplied
answer. The 1 in the shift is a coefficient unit, not an
address. Only j=0 needs to be a genuine algorithm. The
strict interval, public widths and common finite cases are
as in the parent drafts.

**Section 3.** First compare j=0 with j=1 at H, then
change H with j=1, then compare j=1 with j=0 at H'.
The outside uses of (166.1) receive V,R,C,D0 jointly.
They sample X,P,rho and use the actual D0 in K. They
neither know nor need A or F. The comparison's matrices
are independent of the full honest inner coins, so the
entire fixed peer context and supplied input tapes may be
kept. In contrast, the *between* step samples those same
j=1 marginals directly, with A,F available. It is not
postprocessing of a challenge with missing coins.

For centered v from (165.3), take Y v=E*+q c in integers
and D=e_1 v^tr. Then ||E*||<=2^(3 n^2), ||c||<=w q+1
eventually, using max norms. In the proposed coupling

    delta R = -D Y^tr,        delta D0 = -A D Y^tr,
    delta O = 0,              delta K = -A D Y^tr - delta D0 = 0,
    delta L = (-V A + C - F) D + S e_i v^tr = 0    mod Z.

Here delta H=e_i v^tr need only hold after scaling by S
mod Z. This calculation would not preserve a separate D0
or R in the release. Conditional on the inner data and
A,F, the translations of X,P are fixed and preserve
independent uniformity, and the shifts in r,t,rho are
independent-box translations. The costs sum to

    tau = M 2^(3 n^2)/J + M(w q+1)/Jhi + T w B q/q^4.

The two M terms have no factor b': only row 1 moves.
The last term has no inner-dimension multiplier beyond w:
F D is the first column of F times v^tr. There is no
conditioning on box overlap. The independent small and
high integer coins permit the two *different* translations
even at wraparound; translating just r by Y v would not
give this estimate.

On installing 0 and erasing i, H omits the corresponding
coefficient, as in Q165. Generate the extra matrices afresh
from the actual public Y and available rows at each end.
This still costs 4 Ebox(m W d1,B) of [tracks Section 1](tracks.md)
at the prescribed sizes. Thus (166.6) follows for Boolean tests
and its first term does not require the paired remainder as an
input. For j=0 there is one O and one K bank per group and
no separately printed R or D0. The comparison covers all
program data computed from those fields. This review does
not certify the independent array, signed, frame, routing
or shuffle transfers.

## 2. A forward one-column construction

This is a way to handle D0 *without* requesting the secret of
a comparison on V. It allows arbitrary dependence of a chosen
shift on V, but uses just one independent, fresh *uniform*
coefficient column in the postprocessing. I give the more
general inequality first so its parameter restriction is visible.

Use the Q166 experiment with noise width JN in place of Jn.
Write r1,t1 for the low and high parts of R's first row.
For each V generate two private integer a-columns x,z by
any bounded forward algorithm independent of R and all other
coins given V. Write

    d = x + S z,       ||x|| <= X0,   ||z|| <= Z0.

Let gamma be the absolute Boolean gap, at the enlarged sizes,
on just the two outputs (V,y_j), where

    y_j = V d + f - j S e_i    mod Z,                            (A)

f is an independent B-box T-column. No R, address tables,
A, D0, other columns, or promise concerning x,z is supplied
to the postprocessor. The following is an unconditional
upper bound on the joint gap at the original test size:

    beta(JN) <= gamma + 2 a M [ X0(J+q Jhi) + S Z0 J ]/JN.       (B)

**Proof.** From (V,y_j) draw a fresh independent uniform a by
b' matrix Abar, R in its full specified law, N0 at width JN,
and B-box errors in every column except the first. Output

    V,R,    C[:,1] = V Abar[:,1] + y_j,
            C[:,k] = V Abar[:,k] + F[:,k]   (k>1),
            D0     = Abar R - N0.

This algorithm is the same at both ends. In the analysis
put A=Abar+d e_1^tr. Conditional even on V,x,z the new
matrix is uniform independent. C is exactly as requested and

    D0 = A R - (N0 + d R[1,:]),
    d R[1,:] = x (r1+q t1) + S z r1       mod Z.

The second equality removes S q z t1 *before* estimating
translations. Condition on all but N0. Translating each of
its a M boxes by the displayed integer representative
gives (B), charging both endpoints. No substitution of a
marginal law for the joint one is used. Nor does the proof
require computing x,z from (A). The same simulation works
for any fixed extra context generated independently given V
and the postprocessor coins, and in particular for (166.3).
It may retain every original column, even if b'>1.

At the **literal** Q166 widths one may take Z0=0,
X0=2^floor(5 ell/4) in (B). For large z this version of
the bound does not suffice: S J/Jn = Z/q^6 since ell is
odd. This detail does not affect the parent proof.
For an actual variant change just

    JN=2^floor(23 ell/4),    X0=2^floor(5 ell/4),
    Z0=2^floor(ell/8).                                         (C)

Then (B)'s extra term is O(a M q^(-1/8)), negligible in N.
The two contributions have exponents at most 21/4 and
45/8 before dividing by the new 23/4 power. Section 1's
utility estimate changes only by using a JN in place of
a Jn; this is still o(Z). No translation in the middle
coupling touches N0, so tau does not change. Alternatively
keep Jn and shorten J to 2^floor(ell/4), adjusting tau's
first term; the same bounds work. The original, narrower
Jn and the original J should not both be used for this
large-z conclusion.

In particular for (C) the construction reduces the job
to a forward choice of a small number of public columns V
and bounded pads for (A). It is enough to get gamma below
1/(512 C0), C0=2^100. No claim is made that this sufficient
step is necessary, or that dropping D0 without (B) would
prove the comparison.

## 3. Proved instances

**Unconditional baseline for the joint change.** With (C), take
b'=1, a=T, V=Id_T and x=0. One can take independent uniform
z_i in [0,2^(n^2)). Then gamma<=2^(-n^2) by translation
in the designated coordinate alone. More directly, in (166.1)
use A'=A+S e_i when passing to j=1. This keeps C exactly
fixed; translate row i of N0 by S r1, costing at most
M S J/JN. All high terms vanish. This proof works for all T
and uses no generator at all. It is unconditional only for
the joint step, not the inner inactive or upper comparisons.
The price is one full K table per row. More generally
the same direct argument handles an available designated
column of V equal to e_i, with no change to the other rows.

**A generator-output variant.** The point of the following
version is to specify what can be done with an integer
expansion even when the proof is given only generator outputs.

Here is a complete implementation of (A) and (B), changing
V and a as permitted for a variant of the issuer. It uses
a *common* integer expansion across all bit positions and
avoids a signed telescoping argument or a comparison under
dependent challenge data. It misses the price. It also
provides a concrete option when the remaining budget can
pay for some rows in full.

Use only the ordinary uniform local generator black box
specified in [tracks Section 8](tracks.md), at seed length
k0=2^floor(log2(T)/2). Use the same fixed constant number
of compositions for stretch at least k0^5, truncating to
T bits. For large sizes k0=N^Omega(1), so enlarged poly(N)
test sizes and negligibility in N have the stated conversion.
Write t0 for the resulting constant locality, etaG for the
ordinary Boolean gap of the composed and truncated family,
retaining the costs of its fixed number of constituent
ordinary calls. No generator input or internal monomial is
given to the test.

For clarity index a column for each row and each subset of
its local input positions, padding to a=T 2^t0 with zeros.
Use the multilinear integer expansion, as in tracks Section
7: a truth table on d<=t0 bits has coefficient on S given
by the alternating sum of truth values on subsets of S.
Its absolute value is <=2^|S|. With fixed integer V given
by these coefficients and the corresponding squarefree
monomial values u(s) in {0,1}^a, one has

    V u(s) = G(s)   over the integers,   ||V_i||_1 <= 3^t0.

Put kappa=n^2, take independent generator calls on fresh
seeds s_l, and put

    x=0,     z=sum_{l=0}^{kappa-1} 2^l u(s_l).

Then ||z||<2^kappa<=Z0 eventually. In (A), before adding
f, the quantity multiplied by S is exactly

    sum_l 2^l G(s_l) - j e_i.

Hybrid the kappa calls to independent uniform T-bit columns,
one at a time using only the ordinary output. This can be
done on each side including the postprocessing of Section 2.
In the end the sum is uniform on [0,2^kappa)^T, so translation
by e_i costs 2^(-kappa) in TV. This gives concretely

    gamma <= 2 kappa etaG + 2^(-kappa).

Truncation modulo Z and adding the independent f cannot
increase that cost. In particular no XOR-to-integer sign
conversion is implicit. This construction already works at
b'=1, and the same proof pays for all of D0 under (C).

For this V use ||V_i||_1 JN instead of a JN in the read
bound, since V need not be binary. Every tape is still
correct. The row permutation observation need not hold now:
the bound just proved is uniform in each fixed i. The
Q166 change of variables does not use a distributional
property of V. The direct issuer samples its own uniform A
and does *not* expose z or need the kappa proof seeds. All
work is still bounded poly(N). Conditional on the original
ordinary inputs, this proves a joint comparison with the
two Ebox changes, (B) twice, and tau, but at the following
excess cost.

## 4. Price and first gap

For polynomial-in-n a,b' and bounded row norm poly(n), the
change (C) has exactly Q166's physical schedule: all widths
remain poly(n) bits. The two large totals involving Y cost
poly(n)((M/W) T^(184/5)+k_b^(23/5))<=poly(n) M/T global
choices, with U separate. O,K together cost poly(n) T^2
subbank choices for the T^2 groups of T rows; the scalar
account is 2^o(n)[(I+Jsize) M/T+(I/r)(r+Jsize) T^2] with
I=2^floor(h/2), Jsize=2^b, r=T^3. There is no public pad,
new reader or extra label from (B).

The unconditional instance uses a=T, and the explicit
generator instance instead has a=T 2^t0.
Although each tested row uses only a constant number of
these K rows, all their different M-address controls
remain in the action menus. This is order T^3 subbank
options before polynomial factors, and order (I/r) T^3 M
table entries across subbanks. The claimed power saving
does not follow. Identifying just the repeated monomial
names without a quantitative new bound on the resulting
schedule is not a proof of compactness.

**First open step for this route.** Give a forward generator
of (V,x,z) meeting (C), the all-tape norm and physical limits,
with a constructive proof of the required bound on (A);
or bypass (A) and prove the joint change of Section 1 directly.
For the literal unmodified Q166 law a proof of (166.2)
itself is still missing. No such comparison is taken as
an assumption. The parameter xi=1/(4*65536) and
eps=xi/[144(8+xi)] of Q166 are conditional on compactness
and its separate upper transfers. No conclusion for the
unrestricted word contract follows from the full-price
instance.
