# Fresh zero columns for admitting statistically independent carry masks

Role 2, 146675c with direct drafts. [Checkpoint](zero-switch-checkpoint.md),
[bank-shear](bank-shear.md), [plan](../plan.md), [Q167](../direct-cross.md).
**Partial.** The cold-to-warm change can be made statistically for
a modified publisher, with a full iid bank for the pair, without
charging even one ordinary comparison. The auxiliary columns and
right table have to travel through the next change too. I do not
prove their joint change. This is not a bound for unmodified (8)
of bank-shear. No new premise.

The objective remains B for every fixed polynomial positive
NOT/CNOT/Toffoli source bound (n wires, distinct wires, unordered
controls, rightmost first), bounded poly(N=2^n) generation,
exact permutation on all tapes, same wires, public common length
Theta(N^(1-eps)), constant eps>0. Compare all public data and
complete words given both equivalent inputs even at unequal
lengths under nonuniform poly(N) tests and poly(N) fresh calls
with negligible-in-N gap.

## 1. Independent bank shared by the whole publication

Use bank-shear Sections 1,3 including the track construction and
Y with all powers. In particular n/4<=h<=n-3, T=2^floor(h/7),
M=2^h/T, d=n^c for fixed integer c>=3, l0=2 ceil(n^4/2),
Z=2^l0, ell the largest odd integer <=floor(l0/6), q=2^ell,
S=Z/q, a=(d+1)l0, w=2 T(d+1)ell^2. Set

    L=2^(n ceil(log2(log2(n+4)))),   B=L^2,  J=L^4,   JN=Z/L,
    r=ell+1,  a1=(d+r)l0,   A=a+a1+r l0.

An X-box means fair integers [-X/2,X/2), independently entrywise.
Keep H and the two independent tracks per row with just the
selected track genuine. Do **not** make any track warm in the real
algorithm. Draw independent fair binary V0,V1 with T rows, widths
a,a1 respectively. Draw independent

    X uniform a1 by r modulo Z,    Theta,xi T by r B-box,
    z_low r by M J-box,            z_high r by M B-box.

Use z=z_low+q z_high and form the fresh columns and their gadget
decryption matrix

    b = S Theta + xi - V1 X,      V = [V0 | V1 | Bits(b)],
    p = (0 ; X ; G_Z),            V p = S Theta + xi,            (Z1)

where G_Z is the r-block column powers gadget. Thus V has A
binary columns, p has r columns. At Theta=0 these are fresh
encryptions of zero in the direction p; one may also regard (Z1)
as preparing fresh encryptions of independent masks. No security
property of a tagged or jointly issued encryption is used here.

Publish the same types of data as bank-shear (3): the public
tracks, V and

    Lf = V P + S H + rho,         K = P Y^tr + N0 + p z.         (Z2)

P is uniform A by w mod Z, rho and N0 are independent JN-boxes
of shapes T by w and A by M. No bank opening, z or separate term
in either sum is published. Only the displayed bits of b are
given in V. All computations are mod Z unless stated otherwise.

Read Lf Y^tr - V K by the same strict interval. About Z/2
times the answer, a lift bound in the real law is

    S L^3 + (w+A) Z/L + r [ S B J + B(J+q B) ] < Z/8           (Z3)

eventually. This follows by cancellation and S q=Z; bounding p
entrywise would not suffice. The sole extra table term is shared
by all T rows. In particular all these coins may be generated
when the inactive track is an ordinary input with no opening.

## 2. Paying for the masks from cold

After the usual cold installation of a new genuine track n' at
row i keep the old one o selected. Set U=U_{n'}-U_o, with the
ell+1 columns of bank-shear Section 3 (bottom, adjacent, doubled
top). In integers, using the specified lifts,

    Y U=E+q C,    ||E||<=4 L^3,   ||U||<=6 q,
                                   ||C||<=6 w+1.               (Z4)

This is the individual small-image bound there, applied twice;
no equivalence of the two answers is needed here. Keep the
whole bank in (Z1)-(Z2). Add to Lf just

    S Theta U^tr.                                               (Z5)

This permits an independent B-box mask in each output row and
each carry column. The sign is positive for n', negative for o.
In particular it does not first warm the two tracks with
unrelated coins. The joint price of this operation in TV is at most

    tau = 4 r M L^3/J + r M(6w+1)/B + 6 T w r B q L/Z.           (Z6)

Proof: in the sampler with (Z5) substitute

    P' = P-p U^tr,              rho' = rho+xi U^tr,
    z_low' = z_low+E^tr,        z_high' = z_high+C^tr.

In Lf the three changes sum to zero by (Z1). In K the update
-p U^tr Y^tr is canceled by p(E^tr+q C^tr) exactly. V and all
track data are fixed. Conditional on the other coins, the uniform
translation costs zero and the three product boxes give (Z6).
Neither an encryption error nor a key of a challenged track is
used. At this stage both track samplers run with known coins.
The reverse change works just as well when the new track is
selected. The two z scales are needed for this proof: one
cannot treat (Z4) as equality with E over the integers.

A useful variant is to take Theta=0 in the real algorithm. For
that variant the same calculation allows (Z5) whenever a proof
has already introduced the required value of Theta in (Z1).
The cost does not depend on Theta. The iid version above avoids
that preliminary step. For both, the bank must still be accounted
for during the switch.

## 3. Accounting for the remaining dependence

Use the ordinary program on V0 of bank-shear Section 4, once
on each side. In its notation one has a known carry matrix G of
size T by r, ||G||<=2a+2. The shifts of the V0 block of P and
its N0 from that proof keep the whole release fixed **apart from**
needing Theta'=Theta+G in (Z5). This is one translation, not two:
the two signs of the same matrix G in the old proof are opposite.
Its box charge is T r(2a+2)/B. But (Z1) contains Theta.

Here is an exact ledger to make that last qualification precise.
For the comparison only, program V1 at both ends, conditional on
the V0 program coins, as

    V1=[Bits(W) | Bits(W D+S G+eta)],

where W uniform T by d mod Z, D uniform d by r, eta independent
T by r L-boxes. This costs r Ebox(T,L) at each end. In the
one-column hybrid W is the supplied matrix and all other responses
can be formed using fresh independent secrets on W or uniform
columns, as appropriate. The G translation is known at this step;
the earlier ordinary installation on V0 used the original iid V1.
Neither installation asks for openings of its ordinary input.
Ebox is exactly bank-shear Section 1 at the enlarged sizes.

With H_D the vertical stack of -G_{Z,d} D and G_{Z,r} (subscript
after the comma counts blocks), V1 H_D = S G+eta. Translate

    Theta'=Theta+G,       X'=X+H_D,       xi'=xi+eta.

Thus the *actual* public b stays fixed. The remaining change in
K, in the a1 rows belonging to V1, is precisely

    H_D z_low + q H_D z_high.                                  (Z7)

There is no independent second choice of z when computing this
translation. The operation has been performed on the warmed
law, so P and N0 on the V0 block move exactly as in bank-shear
(5), without being asked to absorb (Z7).

More formally let delta be the gap between the old-selected
fully programmed warmed law here and that same law with just
(Z7) added to K. This only records the unpaid term. Translating
the new-selected sampler as above, including the V0 update and
the bank, proves the full scalar bound

    T [ 2 Ebox(u m0,B) + 2 tau
        + 2 (1+r) Ebox(T,L) + a M ell L^4/q
        + T r(2a+2)/B + T r L/B + delta ].                     (Z8)

As in Q167, u is the fixed description width, m0=(d+1)ell;
the ordinary term is tracks (1), at the enlarged sizes. All
statistical charges here are negligible in N. All track terms
are in the appropriate sign even after reversing the warming
because the order o,n' in U remains fixed through this step.
The fair permutation gives the right final real law. No operation
described after an ordinary installation forms part of the
postprocessor *using that same challenge*.

In particular, (Z6) resolves the initial statistical step for
the *adapted* fields. It would be incorrect to substitute (Z6)
for omega_all of bank-shear and use that note's switch unchanged:
although Theta has exactly the desired iid marginal it is used
elsewhere. The size of V1 H_D z in a lift is at most
r[S(2a+2)J+L(J+q B)], by the two scales. This is a read bound
only, not a proof of the gap delta. The conditional calculation
has not removed the need for a joint argument. No estimate for
delta is assumed.

## 4. Physical accounting

The real algorithm is (Z1)-(Z2), with no separate printer for
an error at each row or for any partially evaluated mask.
A=poly(n), w=T poly(n). Q167 Section 4 still charges
T^(28/5) 2^o(n) for Lf Y^tr and (M+T) poly(n) for V K,
including all binary expansions, row selections, table bits
and the actual public track constants. The total
2^(6h/7+o(n)) still permits padding to 2^floor(7h/8)
eventually. All generation costs are bounded poly(N) with
fixed fair-bit draws, and the same finite conventions and
strict interval apply. Conditional on the missing comparison
and the separate upper transfers of Q167, the values would
still be xi0=1/8, alpha=1/65 and eps=1/9360; one needs
negligible error even after polynomially many fresh calls,
not just a constant. No conclusion for unrestricted B.

Boundary cases: (Z4) can have nonzero C at E=0; if G=0 there
is no need to program V1 at all. For a cold dummy track the
sampler never uses (Z4). These facts concern the exact forward
construction, not properties of any assumption.
