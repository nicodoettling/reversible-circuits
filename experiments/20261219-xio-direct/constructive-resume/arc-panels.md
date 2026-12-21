# Paired unit changes: a high auxiliary panel for each edit

Role 2, 146675c with direct drafts. [One-axis calculation](one-axis-program.md),
[nonadjacent toggles](../discovery-resume/arc-issuer.md),
[Q217](../marker-bath.md), [plan](../plan.md).
**Positive partial result.** A paired change can pay *odd*
coefficients by one joint response at twice the precision.
This works for the whole release and does not require the arc
chain to mix. I can apply the change directly to actual
spelling intermediates, but the explicit application still
prints full address arrays. I do not have a power saving for
that application, or a full proof of B.

## 1. General panel rule

Below use large-n parameters

    N=2^n,  p=2^(8 n^2),  Delta=p^2,  q=2 Delta,
    D0=2^(4 n^2),   Q=q D0,   l=log2 Q,
    d=n^c (fixed ordinary c>=3),   u=(d+1)l,   J=2^(12 n^2).

Thus Q divides 2^l0, l0=2 ceil(n^4/2), eventually. I use
this larger p,J to make the explicit statistical losses
negligible in N even on polynomially many arcs. All widths
are polynomial bits. Use an arbitrary list of r<=poly(N)
panels with binary message columns A_i on s<=poly(N)
sites. Use a second address y in a set of size w<=poly(N)
and arbitrary binary rows W_i(y) **given to the generator**.
The paired change below holds W fixed. The target bit table is

    f(x,y) = sum_i A_i(x) W_i(y)     over F2.                 (A)

A table with just one address index can take w=1. Use
a public family of subsets I of the panel indices of size
at most poly(N) in total. For each I choose a binary
coefficient row W_I from W and public data only. It must
stay the same during the relevant change. The family,
not the particular update under comparison, is part of
the printer. There is no separate activation bit.

Each panel has its own independent uniform s by (d+1)
matrix B_i=[G_i,g_i] and key k_i over Z/Q; issue B_i and

    P_i=[floor([B_i k_i]_Q/D0)+p A_i]_q.

Apply (2)-(3) of one-axis-program with V=1: there are
public H_i (quotient bits grouped into residues) and L_i
(doubling columns), and a private integer carry C_i with

    P_i-H_i bits(k_i) = p A_i+C_i mod q,    0<=C_i<=u.

For every set I, concatenate the public matrices B_i
horizontally in fixed order as B_I. Generate an independent
key b_I modulo 2p D0 and issue the single s-vector

    P_I^+ = floor([B_I b_I]_(2p D0)/D0).                      (B)

This is the high auxiliary panel. Its carry C_I^+ is
defined by the same binary digit formula at V=1, using
the concatenation, so 0<=C_I^+<=|I|u. Since 2p divides q,

    P_I^+ - [H_I]_(2p) bits(b_I) = C_I^+ mod 2p.

Extend the shorter key by zero high bits. No copy of
B_I is required other than its deterministic construction.
No public response with a true error attached is used.

Make a common linear module from all the P_i,H_i,L_i and
P_I^+,[H_I]_(2p), with arbitrary coefficients in the
opposite index y. Take independent uniform J-boxes rho
on exactly the L slots (including all y). Issue a
canonical representative for the following image:

    b = Delta f + p sum_i C_i W_i + p sum_I C_I^+ W_I
                + sum_i L_i rho_i    mod q.                  (C)

Indeed use p times the coefficients just displayed under
the two panel relations and add rho. Since p 2p=q, the
high panel relation suffices even for an odd multiple
of p. The representative is the public Smith section
of one-axis-program Section 2; no additivity is used.
One may alternatively use the checksum of that section
for a group. At a single comparison it is enough to
compare the public columns and b: the genuine normalized
word is a fixed function of the image within its fiber.
For precision, in a reduction given just such an image
one need not solve for any private data. For the proof
below the postprocessors can generate **all** the
private coefficients from their own independent k_i,b_I
and rho. The coupled tapes use equality of images to
deduce identical representatives. They never require
a preimage procedure on supplied responses.

There is no exceptional tape for reading. At each address
a centered deviation from the intended bit times Delta
has a lift bounded by

    p u (r+sum_I |I|) + r u J < q/8

eventually. Use the usual strict open interval (q/4,3q/4)
on the canonical output. Every input field, power,
doubled column and coefficient is included in the comparison.

## 2. A joint transfer with no unpaid product

For one I, change any of the A_i in I, leaving all others
fixed. Suppose

    sum_{i in I} (A_i-A'_i)=0 mod 2   at every site,
    W_i=W_I for every changed i.                             (D)

The second equality only concerns the *coefficient rows*
of changed signals; no public test of equality of those
rows is part of the algorithm. It implies equality in (A)
when combined with the first condition (unchanged terms
are zero). Assume all W_i and W_I stay fixed in both runs.
In particular for a pair of panels one may toggle the same
site set on both, even when their bits have different signs
of change. For other printed auxiliary panels take no
change of b_J. They may overlap I arbitrarily.

Write I0 for the changed indices, dI=|I0|. Plant in each
i in I0, independently,

    g_i=G_i t_i+p D0 (A_i-A'_i)+eta_i mod Q,

as in (10) of one-axis-program. One ordinary term e0(s)
per column and per side suffices, using Section 3 there
with n1=s, B0=2^(n^2). At each such comparison the marked
keys k_i and **every** b_J are generated independently by
the reduction. A comparison can sample all other columns,
whether already programmed or not. It does not need t_i
or eta_i from a supplied column. This includes all the
high responses of overlapping sets. All external packet
and paired spelling data may remain with the test.

In the intervening proof sample the full planted tapes.
Use h_i=(-t_i;1) and translate the independent uniform keys by

    k'_i=k_i+h_i mod Q                 (i in I0),
    b'_I=b_I - (h_i : i in I) mod 2p D0,                      (E)

with zero increments for unchanged slots. All translated
keys remain independent uniform conditional on the program
coins. As in (11), the P_i agree except for total loss
dI (2^(-d)+s B0/D0). In (B) the message part of the
change is -p D0 sum_i(A_i-A'_i), zero mod 2p D0 by (D).
It is this congruence, not an expectation or an assumption
about any packet, which permits the extra bit. The noise
part is -sum_i eta_i. The chance of changing the rounded
response (B) is at most 2^(-d)+s dI B0/D0 if I0 is
nonempty. To see the required phase uniformity, first
substitute one planted g_i into the dot product, absorbing
its t_i times the last coordinate into the first d key
coordinates of that block. This vector is uniform mod
2p D0 independent of G_i given the last coordinate and the
other coins outside that G_i. Charge all even coordinates
as in (11); otherwise each row is uniform. At I0 empty
there is no change.

On the good tapes (13)-(14) with V=1 give

    C'_i-C_i = -E_i - L_i m_i,
    (C_I^+)' - C_I^+ = sum_{i in I0} E_i - sum_i L_i m_i^+,

where E_i=(S_Gi(t_i)-[g_i]_D0+eta_i)/D0. For the second
line take the opposite increments on the corresponding
blocks of the b_I digits. Each m has entries of absolute
value at most one, including the last outgoing digit,
and only the actual proof keys are used. The auxiliary
floor is on a **sum**, not a sum of independently rounded
responses. Equality of its rounded value ensures no
crossing of the D0 cell for the aggregate noise. This
justifies the second line even if individual summands would
wrap. The signed E_i terms in (C) thus cancel exactly,
because they have the same right coefficient W_i=W_I.
For each L slot translate rho by the opposite of the
remaining change in that coefficient. Its height is at
most 2p. By the interval bound on all affected boxes,
the entire Boolean gap is bounded by

    2 dI e0(s) + (dI+1) 2^(-d) + 2 s dI B0/D0
                         + 2 dI u w p/J.                      (F)

In particular this is a *unit* transfer under (D) for
both signs of the edit, not a transfer by two units.
The calculation only conditions the statistical estimates
on sampled tapes where appropriate; no ordinary challenge
is selected on a good event. At V=1, L_i uses exactly
log2 D0 columns per ordinary coordinate, so u is a safe
overcount. Polynomially many transfers give negligible
total loss subject to the same enlarged-size eta0 input
as in one-axis-program. The procedure does not know which
comparison will be made.

## 3. Application to actual ordered lines, and the price problem

Use the binary optional-gate template J of
[arc-issuer Sections 1-2](../discovery-resume/arc-issuer.md).
Use the line of length 4m+2 and the held T, m=2^o(n)
at the initial Q134 scale. In the proof any valid arc
i<j satisfies g_i G=G g_j for the actual intervening
product G. Evaluate in rightmost-first order on the
given spelling. For a fixed binary observable a of the
current point let

    A_k(x) = a(point before slot k) XOR a(point after slot k).

Include the held T as a slot in this computation or
start just after its application, consistently at both
endpoints. A_k is evaluated by the genuine word, not
chosen by the issuer from the action alone. The values
are computed on all required x by forward runs, which
cost polynomial time in N. Use one coefficient W=1.
The XOR of the A_k gives the change of a over the line.
For an output bit of the conjugate shape use the Q217
initial row point with z=0 and the bit distinguishing
0 from 1 after the full word. This includes the case
of the identity on the row.

In one proof edge, only slots from i through j can
have different contributions. Both the entering and
the exiting points agree by the legal arc equation.
Thus the XOR of all the changes **inside that interval**
vanishes at each input. A pair of endpoint panels alone
would not be justified: interior point trajectories can
differ even with the same interior letters. Include
one panel (B) per allowed interval, or just one for the
whole line. Condition (D) now holds, including at the
center transfer and at all dormant mirror changes.
Consequently (F) compares the full releases along the
length <=4m+2 path between the prescribed starts. The
same proof even applies directly for the whole-line
group on two equivalent spellings. Neither mixing of
the arc chain nor a sample of a second spelling is
used. Padding blanks, unequal input lengths and the
reverse orientation give the same telescoping identity.

**This does not close B.** The explicit use above takes
s=N/8 for the row bit, and actually prints its high
panel and the G_i on those sites. Even before expanding
the reader this is full address price. The H,L and high
panel terms can be evaluated by direct scans at cost
N 2^o(n) for a single bit with the initial template
size, not the required fixed power saving. No claim is
made that an exact law on a table is an exact short
word law. The exact equality here is on coupled good
tapes of the programmed change; the end-to-end law
comparison uses (F), not equality of distributions.

The useful compact case of (F) would instead scan an x
axis of length s and a y axis of length w, paying
poly(n)(s+w) times the literal sum factor for the
number of terms. For r and the total size of the set
family 2^o(n), this is (s+w)2^o(n), by the same separate
lookup, product and integer sum accounting as Q164.
Indeed there are O(u(r+sum |I|)) columns of polynomial
bit width; one value and one coefficient per term are
selected separately. One can expand the final threshold
by the Q164 23/5 sum rule. Matrix elimination is bounded
poly(N) and not printed. The full row computation just
given does **not** make such a separated representation:
turning each y into its own coefficient unit in (A)
would require w copies of the left data. Equivalence
of ordered words does not give equality of arbitrary
private right coefficients. In particular this lemma
does not by itself allow the right factor or its carry
in (7) of one-axis-program to change in an uncharged way.

**First gaps.** For the direct rounded group I still
lack the one-axis changes in (17) of one-axis-program.
For the arc application I lack a compact realization of
the changing trajectories, or another way to pay for
the coefficient changes while retaining the paired
unit cancellation. No new assumption is made. The goal
and finite conventions remain those of the contract;
no unconditional B or cryptographic B is claimed.
