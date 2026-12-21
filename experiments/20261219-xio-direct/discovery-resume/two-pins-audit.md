# Two pins: audit, stronger hitting estimate and exact interval threshold

21 December 2026 on 146675c with direct drafts.
[Two pins](../two-pins.md) Sections 1-6, [Q226](../all-arcs-cut.md),
[overlay](../hurwitz-overlay.md). **Keep. No blocking issue found.**
Unconditional at the stated optional-template scope. No claim
for the unrestricted sampler, transpositions or comparison B.

## 1. Conditional law and order

Use p=1, d>=2, D=d^2, m=D+5, L=4m+2, n>=2d+5.
Rightmost factor acts first. The ordinary A,B,C,E gates
and involution T are as in Q226. Moving C and E across
the other payloads is valid for every mask: both just
toggle bit 2 using untouched high controls. This does not
commute A past B. In particular J=C A B E A B still has
the identity masks

    (C,A,B,E,A,B) = (uv,u,v,0,u,v).

The right-active equations (TP2) follow from the same
intersection as before. C=1 singles out the full mask;
C=0 has **three** possibilities, not one. Only the binary
distinction is needed. The starting masks differ in C and
the two B's. Two center flips and three mirrored pair
flips give the indicated path through the dormant side.

With f and C4 fixed on the right, e=0 and the possibilities
above are independent of the three-copy equation. In that
equation there are m-2=D+3 pivots: one A, one B, one C
and all D distinct E's in copy 1. After solving A,B and
the E's by parity the C coefficient is affine with unit
pivot, regardless of the free bits. Thus there are
2^(3m-(D+3))=2^(2D+12) completions per allowed (u,v).
The E triples are independent uniform even triples, even
given the resulting non-E bits. On the left C4 is a
nonpivot of the three-copy equation with pivots in copy 2;
the count is four times 2^(2D+11). There is no reweighting
between orientations when f is fixed. With just f pinned
both original starts have the very same right conditional
law. With f released too, line reversal gives equal counts.
The three-way draw is mathematical unless implemented with
the stated rejection convention; the finite cap cost checks.

The rotation must include the final deterministic T. Rotating
AB=id to BA=id preserves exactly the joint assignment set.
After f,C4 there is a contiguous remainder of L-2 variable
slots and one deterministic symbol T in the interior. This
is a valid conditional interval on that layout, not a length
L-2 ordinary interval of the original unrotated line. The
two-pin draw is conditional on the whole product fiber, not
an additional unspecified component constraint. In the new
layout the only adjacent equal optional types are indeed
the B's at the join of copies 2 and 3. Legal adjacent
Hurwitz steps at unlike types cannot change their bits.

## 2. Coupling and an improvement to (TP1)

Require the overlay's exogenous schedule, **independent of
the random pair choices as well as update coins**, with
the permitted orientation branches preselected. Use only
the prescribed permutations within each E triple. In the
unconditional right-only scan, fixing that schedule and
all chosen pairs leaves a product of the core and the
D triple processes. A single-coordinate redraw of a triple
is forced; a redraw of two or more gives fair marginals.
This applies to the long interval, shorter intervals and
ordinary pairs, without assuming that two bits of the same
triple are independent. The long redraw explicitly renews
every triple. Following a position backwards through the
permutations is legitimate without knowing which random
pairs previously occurred. Conditioning on survival in the
actual scan in place of this right-only scan would not be.

Write rho=1/binom(L,2). For this pair scan all D positions
in copy 1 must be zero at a potential transfer: neither
center is an E slot. Keep all D, and give each traced
position **both** possible partners in its triple. Given a
set of k marked indices the 2k pairs at any previous step
are distinct. Exactly one unordered pair is sampled, so
their union probability is 2k rho, even though two of
them may share a position. If the two centers are chosen
and transfer is feasible, the actual conditional probability
of transfer is 1/2 (two assignments); otherwise it is zero.
The marking calculation in the draft thus strengthens to

    Pr[first transfer by t]
       <= (rho/2) sum_(u=1)^t E[(1-2k rho)^(u-1)]
       <= t rho 2^(-D)/2 + E[1/(4k); k>0]
       <= t rho 2^(-D)/2 + (1-2^(-D-1))/(D+1),
       k ~ Bin(D,1/2).

The last line uses 1/k<=2/(k+1) and the binomial sum.
Until transfer the separating indicator remains fixed, so
subtract twice this upper bound from one for a TV lower
bound. If a two-pin redraw precedes every pair in the sense
that one has already occurred before the **first** pair,
omit the entire (D+1)^(-1) term: in the right-only process
the product uniform even-triple law then persists for every
fixed schedule. No factor for the number of such redraws is
necessary. The stated 2 sum eta_j allowance follows by a
stepwise maximal coupling on each of the two starts.

## 3. Interval length D+3 still works; D+4 crosses

In the original line the two centers are 2m+1 positions
apart, so none of these intervals can transfer. In J4 the
positions are C at 1, A at 2,D+4 and B at 3,D+5. An
interval of length D+2 excludes a full matching pair.
Even **D+3** cannot change membership of S. To change C
in the right orientation requires changing at least one
of u,v, hence covering C and both A's or C and both B's.
The minimum such length is D+4. The right-only coupling
and bound in Section 2 therefore extend through D+3.

This threshold is exact for preserving S. Refresh positions
1 through D+4 of J4, holding its last B and the rest of the
line fixed. The conditional leaves v fixed, resamples u
fairly and sets C=uv; the E entries are forced zero. From
the full mask it exits S with probability 1/2. For a
quantitative check, repeat this interval **after** each
two-pin draw, without other operations, in right orientation.
On the pin C, the round has

    Pr(C'=1 | C=1)=1/2,       Pr(C'=1 | C=0)=1/6.

For the second probability exactly one of the three pairs
has v=1, then u must be one. The pin gap multiplies by
1/3 per round. After s complete rounds and one more
two-pin draw the TV between the **whole** laws from the
two specified starts is exactly (1/3)^s: the last draw
uses the same two disjoint conditional laws given C. This
is a direct comparison, not a mixing claim on all lines.

## 4. Exact one-step rate for the added Section 6

The invariant-kernel argument in (TP2a) works, including
for an adaptive rule whose **combined** kernel preserves
each stated conditional law. The full uniform mass 1/8
follows also from Section 1 above. In fact there is an
exact conditional rate. For a uniform mask on a single J
its payload value is uniform on a group of order 2^(D+3).
The coordinates of a value are the two linear coefficients
on a and b times input bit 1, the coefficient on ab, and
the D E coefficients. These triangular maps are closed
under composition (only ab acquires a cross term). Each
choice has four masks: the two pair parities leave two
independent free bits, and C,E are then forced. The
coordinate functions are distinct, as is also seen by
testing one monomial at a time.

Under either pi_c the full J2,J3 masks are independent
uniform, since each pair has exactly four completions in
J1. Consequently J1=J2 J3^(-1) as **payload values** is
uniform too. On a right line the centers can transfer
if and only if J1=id: necessity is the left condition;
for sufficiency J4=id and J2 J3^(-1)=J1 give the second
left condition. The exact conditional exit probability
at a uniform pair opportunity from pi_c is therefore

    rho * 2^(-(D+3)) / 2 = rho 2^(-(D+4)).

Thus (TP2a) holds with 2 t rho 2^(-(D+4)) subtracted
from one. In the stated stationary mixture the normalized
outflow of S is exactly alpha rho 2^(-(D+4)). This uses
the full uniform orientation fiber, not just fair E bits.
Neither exact rate need hold conditionally after survival.
