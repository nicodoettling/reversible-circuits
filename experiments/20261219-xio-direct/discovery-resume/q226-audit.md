# Q226 independent audit and a direct joint refresh

21 December 2026 on 146675c with direct drafts.
[Q226](../all-arcs-cut.md), [Q220](../arc-balls.md).
**No blocking error found**, including from the two
prescribed starts. The last section below is a constructive
bypass on that template, not a rate assertion for its
small updates. Rightmost first, positive NOT/CNOT/Toffoli
on the stated n wires. Proof reading and algebra only;
no experiments or cryptographic premise.

## 1. Exact action and the separating set

Write the mask of A B A B C E in displayed order as
(r_1,s_1,r_2,s_2,M,Z), with column vectors and binary
matrices. On low input bits alpha,beta of weights 1,2
the update from the **original** bits has the form

    alpha += a^tr r,
    beta  += (b^tr s) alpha + a^tr U b + x^tr Z y,
    r=r_1+r_2,   s=s_1+s_2,   U=M+r_2 s_1^tr.                 (A)

This follows by applying B_2 first and using the change
from A_2 in B_1. The four coefficients are unique by
testing high unit vectors and both alpha values. Thus
identity requires paired A and B masks, the matching
rectangle of C bits, and zero E. This checks both starts.
Leaving the full rectangle for another identity deletes
a complete row or column and its two selector bits, hence
costs >=p+2 even if other rows and columns also change.
This isolation concerns the full rectangle, not every
identity mask. It suffices in either direction.

The payload is disabled at the all-zero high row. The
two centers must have opposite bits. Every row of every
payload is in the repeated four-point group G, including
inverses and arbitrary products. For g in G to have
T g T in G it must preserve T{0,1,2,3}={0,1,2,4}.
As it preserves the two halves, it fixes 3 and 4, then
0 and 7 by repetition. The only remaining nonidentity
choice gives (0 2)(5 6) after conjugation, not repeated.
The intersection is therefore trivial even row by row.
The cancellations in Section 3 and the need for a transfer
to cross the specified cut now follow.

The short path is valid: transfer immediately, change
the equal masks 3,4 together at the p^2+4p-2 differing
positions, transfer back. The two A_1 bits were already
selected. A size-r random-scan kernel can execute each
flip by selecting a superset and leaving the other bits
fixed. This does not mean every **particular** r-subset
contains the requisite pair. For r=2 a single-bit change
is impossible (all letters nonidentity), giving the
stated lazy pair law.

## 2. Flow and the actual starts

Conditional on the other coordinates in right orientation,
the E triples have independent even parity constraints.
An arbitrary even change in one triple is a pair edit, so
the conditioning does not split those choices across
components. Each uniform conditional update is symmetric.
On the indicated component reversal interchanges 1,4 and
2,3 and the two centers, preserving the graph and its
uniform law: the reverse of the second start is reachable
by the stated fill, transfer and erase. Thus the positive
cut mass is at most 1/2. Every exit needs both centers
and zero on all currently unselected first-copy E bits.
This proves the claimed stationary flow and indicator
gap bound.

For the starts, couple a right-only draw whenever the
actual update stays right. To bound the first transfer
take a union bound over possible transfer steps of the
**unconditioned** right-only process. Eligibility is a
necessary condition depending on that process and the
current subset; no survival-conditioned law is needed.
After a simultaneous 1,2 visit at a fixed index the first
bit is uniform. A later visit selecting just that bit
of its triple forces its old value by parity, a visit
selecting it with another makes it uniform again, and a
visit omitting it leaves it unchanged. The product of
these transition laws across indices is exact given the
schedule, even when their visits occur in the same step.

Given a current center-containing subset choose any fixed
D-r indices outside its first-copy E positions, by a
rule depending **only** on this subset. The earlier subsets
are still independent uniform draws. Marking each selected
index independently with probability 1/2 gives exactly
2^(-K) for avoiding a mark on the K visited pairs. With
k marks the two-pair inclusion term is (r)_4/(L)_4
<=rho^2 (zero if r<4). Hence the one-step hit probability
is >=k rho/2 as D rho<=1. The binomial law of k is the
same for each possible current subset. Consequently one
may sum the geometric bound over times despite selecting
different sets of indices at different times:

    sum_(u=1)^t rho E[(1-k rho/2)^(u-1)]
       <= t rho 2^(-s) + E[2/k ; k>0]
       <= t rho 2^(-s) + 8/(s+1),     s=D-r.

Here E[1/(k+1)]=(2-2^(-s))/(s+1). In fact s=D-r+2
also works because two selected slots are centers.
For d>=2, r<=p+1<=d+1 the author's s is positive.
Without a transfer the first start cannot enter the
cut and the second cannot leave. The two losses add,
giving (226.1). For t<=2^floor(D/2) the last term is
at most rho 2^(-D/2+d+1), and D-r+1 is of order d^2.
This verifies both asymptotic examples, including fixed
p=r-1. Nothing here concerns subsequent printing.

## 3. One exact joint update on the same template

There is a direct constructive alternative to waiting for
a transfer. The payload parameters (r,s,U,Z) in (A)
form a group: in a product g g' add the four arrays and
additionally add r' s^tr to U. The cross term follows
by substituting alpha after g' into g. Inversion keeps
r,s,Z and adds r s^tr to U. Every parameter tuple has
exactly 2^(2p) masks: draw r_2,s_1 freely, then use

    r_1=r+r_2,   s_2=s+s_1,   M=U+r_2 s_1^tr.

Thus a uniform payload action is just four independent
uniform arrays, and a conditional mask is a bounded
product of fair bits. No orbit of partial actions has
to be listed.

More generally start with any supplied J-mask of payload
action W computed by (A), and aim at the line product
W^(-1) T W before the held marker. Trivial intersection
as above gives the following exact alternatives:

    right: J4=W, J2=J1 W^(-1) J3;
    left:  J1=W, J2=W J4^(-1) J3.

For example in the right case P T J4=W^(-1) T W gives
W P=T W J4^(-1) T, with P=J1^(-1) J2 J3^(-1).
Both factors are forced to identity. The other case is
the same cancellation at the opposite center.

Choose orientation fairly, sample the two free payload
actions independently uniformly, compute the others and
draw all four masks independently conditional on these
actions. The orientation sizes are equal by the common
fiber count. This samples the whole line fiber exactly,
in O(p^2+d^2) binary work up to indexing, including from
both Q226 starts with W=I. It is not the prescribed
r-slot kernel. The method generalizes to a payload group
with known uniform action sampling and constant-size
fibers in the sense of equal multiplicities, provided
conditional masks can be sampled and the same orientation
and trivial-intersection statements hold. For general
W the line represents the conjugate, not necessarily
W after appending T. No unrestricted B claim.

## 4. Added Section 7: targeted sweep

The targeted heat baths in the appended section check out.
Within either right-orientation equation, expand inverses
by reversal. Exactly the displayed B-before-A pairs enter
the cross term, since A is then applied first. Changing
one free A_i and its parity pivot affects no cross
coefficients outside row i, regardless of which copies
they occupy; similarly B_j affects only column j. The
specified C pivots therefore suffice, and uniqueness for
each value of the one free bit proves the conditional
law is fair. C and E have only their own parity pivots.
Each step leaves all other free coordinates untouched,
so no stationarity assumption is needed for the sweep.
The history-isolation argument requires at least p+2
changed bits while remaining right, and the sweep attains
that maximum update size. This is separate from the
random-subset conclusion.

Independently, (A) gives 2p+p^2+D free action parameters
per unconstrained payload. Hence the full fiber logarithm
is 1+2(2p+p^2+D)+4(2p)=1+f0 as stated. For the general
wrapped W in Section 3 here, merely replace the two
right-orientation identity targets by W^(-1) for the
three-copy equation and W for J4. Prescribe their known
coefficients on the right of the same triangular pivot
system. The affected-pivot sets are unchanged. Reversal
still preserves the fiber since W^(-1) T W is involutory.
