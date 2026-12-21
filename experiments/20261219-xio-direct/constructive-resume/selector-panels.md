# Two-choice encoder: exact rank coding and a sparse switch

Role 2 on 146675c with direct drafts.
[Q228](../selector-keys.md), [transfer audit](selector-audit.md),
[binary bank](one-strip-bank.md), [plan](../plan.md).
**Constructive partial result, not a proof of Q228 or B.**
This is an actual setup, encoding and reader for every message.
It has perfect utility and no private companion-key issue. The
positive comparisons below take the change from an arbitrary
sum of 2d products to a *single* binary switch involving the
product of two thin arrays of iid sparse bits on the proof
tapes. I have not compared the last two literal laws.

Keep the full scope and finite conventions of the transfer audit:
every fixed polynomial positive source bound, rightmost gate first,
exact on n wires on every tape, N=2^n, bounded poly(N) generation,
fixed Theta(N^(1-eps)) label count, negligible-in-N gap under
nonuniform poly(N) tests with both equivalent spellings (including
unequal lengths), the entire data and poly(N) fresh calls. This
uses the spelling-derived packet messages; it is not an algorithm
for recovering a witness from an answer.

## 1. Public tables and the single selector coordinate

Use the Q228 parameters including l=T^2, T=2^v,
v=floor(b/65536), d=l Rbase, W=2^floor(b/64), m=M/W^2,
k_b=2^(2 floor(b/8)), K=2 k_b. Work for large n. Let

    k=2^(4v-2),   delta=1/sqrt(k)=2^(1-2v),   p=k+2d.        (1)

Here k is a new independent ordinary dimension, not k_b
and not the upper frame parameter. The algorithm works
entirely over F2.

The **only** full selected data needed at the group level are
the bits U[j]. Take H=[D | U], always using exactly the
chosen selector. Write c=(z;sigma) and F for the tilewise
product A B. The total selected answer column is Y=F+H c.
Setup samples independently at every tile

    G=[G0 | G1]   of size W by p,
    J=[J0 ; J1]   of size p by W,

with all entries independent fair. The subscript 1 denotes
the last 2d positions; no signal is planted in setup. These
are side-record fields, not p bits at every full address.
They can be duplicated into the row data. There is no master
opening and no need for two separate response keys at an
address. The comparison includes the whole setup, even fields
used only at encoding.

For a coefficient vector (a,b,c) define the public binary map

    R(a,b,c) = G a + b J + H c,                             (2)

where a,b have shapes p by W and W by p separately on every
tile and the last part is global. Define linear projections
P,Q of size W by W, separately on each tile, by choosing
deterministic complements to im G and the row space of J.
For a column, P projects along im G, and for a row,
multiplication on the right by Q projects along the row
space of J. Thus P G=0 and J Q=0. Fix the basis extension
orders even at deficient rank. Set

    pi(X)=P X Q,      Lambda(a,b)=G a+b J.                    (3)

These are forward operations, not factor extraction on a
supplied answer. At setup retain linear decomposition maps
L,R0 with I-P=G L and I-Q=R0 J, by keeping the corresponding
basis operations on G and J. Then

    X-pi(X)=G L X + P X R0 J.                                (4)

Thus pi kills precisely the image of Lambda. The dimensions
of P X R0 are W by p. No choice of left or right basis depends
on a message.

## 2. A literal encoder and exact reader

For one message form

    Bsmall=pi(F)=(P A)(B Q),
    h=(L F, P F R0, c).

Give the deterministic rank code of Bsmall of width d per
tile. A forward construction is to take in order the columns
of B Q independent modulo the kernel of P A, express subsequent
columns in these coordinates modulo that kernel, and apply
P A to the selected columns. Pad unused entries by zero.
This is the first-column code of the generated product,
so equal products give the same string, including at zero
rank. It need not and does not retain the original factor
choices. Apply a fixed *linear* section N_R along ker R
in the coefficient space of (2) to h, using fixed echelon
operations on the public matrix. Give the resulting entire
vector as well. The setup matrices and the two linear maps
are not confused with the least-residue section at other
moduli. All coefficients are supplied by (4) and the message;
there is no step seeking a private input of another encoder.

For the requested address read the bit

    Bsmall + R N_R(h) = F+H c.                               (5)

This is exact on every tape, independently of setup ranks,
whether U is zero or not, and at either sigma. It is the
selected value, not just a parity class of values. The last
coordinate of the **normalized** vector is used as the
coefficient of U; do not make a separate clear copy of the
original sigma or the list index. This normalization alone
is not a comparison of that coefficient.

At fixed public data two inputs with equal Y and identical
Bsmall give **identical full encodings**. Indeed (5) gives
equality of the R images, hence of the normalized vectors.
In particular a change of raw factorization or a change
by any member of im Lambda that is compensated by H c
costs zero. This statement concerns the *entire* literal
pair of fields. Real and Sim compute just their own inputs
and the same algorithms, with independent setup between
groups. The encoder can ignore fresh private coins.

## 3. Two ordinary installations, including all companions

For the proof only on the two actual Q228 lists let

    A*=[A_0 | A_1],  B*=[B_0 ; B_1],
    b*=(z_0+z_1;1),      H b* = A* B*.

In particular A*,B* use the absorbed switch bits, not an
extra uniform-factor hypothesis. At each tile change G1,J1
to

    G1 = G0 S + A* + e,         J1 = T0 J0 + B* + f,           (6)

with independent fair S,T0 of shapes k by 2d and 2d by k
and independent rate-delta error bits e,f of shapes W by 2d
and 2d by W. The program uses a separate draw on each tile.
The actual setup did not receive these factors. This step
is exclusively a comparison under the independent binary
decision input used in [omission Section 1](omission.md):
a fair W by k matrix with a response to an independent
uniform k-bit column and independent rate k^(-1/2) noise,
versus a fair independent column. Use transpose orientation
for J. Denote the Boolean cost by eta at the required
enlarged nonuniform poly(N) size. W,N are polynomial in k
with fixed exponents at (1), and the loss must remain
negligible in N after the polynomial hybrid count. No
conditional decision statement on a particular G0 or
an error-dependent output is used.

Install one column at a time for G, and one row at a time
for J. Given an ordinary input, use its matrix for the
common base of that tile. Add the actual A* column or
B* row to the supplied response. All earlier such columns
or rows on that base use independently generated ordinary
tapes, and the remaining uniform ones need no opening.
The proof samples the packet data and D before this
independent input, forms U, and runs both setup processing
and actual encoding using (2)-(5). In particular all l-1
ordered companions can be made from their exact inputs on
the *same* G,J. No one needs the ordinary S,T0,e,f for the
changed column, even in the checks or in a deterministic
coefficient normalization. Public data and both original
lists including all disabled tape bits can be supplied.
One side costs <=4 m d eta. Erase by the reverse changes
at the other side at the same cost.

## 4. What moves between these comparisons

Now generate the full (6) tapes directly. The following
identity is exact, not a statement about samples of a
residual conditional on any public information. Per tile
write D_L=(S;I) and D_R=(T0 | I), so

    G D_L = A*+e,         D_R J = B*+f.

Then

    H b* = G D_L B* + e D_R J + e f,                          (7)
    Bsmall_0 + Bsmall_1 = pi(e f).

In (7) the two e B* terms cancel. No correction involving
a true input factor times an error is left. For the *whole*
second field the exact displacement from 0 to 1 is

    N_R( D_L B* + L(e f),  e D_R + P(e f) R0,  b* ).          (8)

Indeed the R image of that vector is pi(e f) by (4),(7)
and the two H b* terms cancel. This is precisely the
difference of the R images in (5), and the coefficient
section here is binary linear. Equation (8) therefore
also accounts for **every** bit of the selector and
linear header, not just the two side lists. Neither b*
nor the coefficients in (8) are extra fields given to
the reader. For example when e f=0, (8) is the zero vector
even though the raw last bit is one.

Let gamma record the actual difference in Boolean
expectations on the two fully sampled intermediate
publications at the same enlarged size. Compare the rank
code in Section 2 to its version for Bsmall_0+pi(e f),
and the entire normalized vector to its translate (8);
retain the full context and the companions. The new
rank code is also width d by the equality to Bsmall_1.
This gives the Q228 group estimate

    beta <= 8 m d eta + gamma,       p_overflow=0.             (9)

There is no multiplication of gamma by l or by m. It is
an unproved change in this particular proof, not another
premise. Formula (7) gives no right to use an ordinary
decision comparison with e f attached. All steps involving
the two actual noise arrays are *between* those comparisons.

### Size of the remaining correction on the generated tapes

For a fixed address the 2d products have independent
Bernoulli(1/k) entries. Their parity has mean

    p0=(1-(1-2/k)^(2d))/2 <= 2d/k.

Consequently E wt(e f)<=2 M d/k and the mass of
wt(e f)>M/T is at most 2d T/k<=8 Rbase/T eventually.
This is below any fixed positive constant eventually,
including the numerical Q228 overflow budget. It is
not itself a negligible-in-N bound. No independence
between cells was used. A stronger tail follows from
independence between whole tiles: for the m tile weight
fractions in [0,1] the means are <=1/(2T) eventually,
so Hoeffding's exponential-moment bound gives
exp(-m/(2T^2)) for exceeding 1/T in the aggregate.
Indeed a centered variable in [0,1] before centering
has log moment generating function with second derivative
at most 1/4, also under every exponential tilt, by the
variance bound on that interval. Multiplying the resulting
bounds and optimizing the positive exponent gives the
stated tail.

A concrete use of this calculation is a common *approximate*
reading on the joint proof tape: keep Bsmall_0 on both
sides and add to the first side's representative the
normalized coefficients (D_L B*,e D_R,b*) on the second.
The image change is exactly e f before projection. Thus
the *address disagreement* for this alternate intermediate
read is within M/T with the above probability. It is **not**
the actual second encoding and not a comparison even of
these approximate programs. Adding the missing projected
code and the correction (4) is necessary for the exact
second field. In particular P and Q need not preserve
Hamming weight. A single residual one at (x,y) gives
(P unit_x)(unit_y^tr Q) after projection, not necessarily
the same one-cell array. Even a small set of differences
on two known tapes is not a common public erasure list.

## 5. Physical budget and verdict

At (1), p=k+2d<=T^4/2 eventually, and even 2p+d<=T^4
eventually. Per (t,x) keep the p G bits, p normalized
opposite coefficients and d code bits. Per (t,y) use the
same counts for J, its opposite coefficients and the other
code half. The K+1-bit normalized header fits K T^4.
The p and d products, and the K+1 linear terms in (5),
are one parity of binary ANDs. The only group-addressed
control is U, apart from the external U0. Matrices and
all setup copies therefore fit Q228 Section 4, with
poly(n)[(M/W)(p+d)+K+M/T] global options including
clears and corrections, and poly(n) T^2 batch options
per subbank. Echelon and normalization matrices are
generation-only. All work is bounded poly(N), including
for arbitrary inputs. No sampling loop depends on a
favorable rank, error or key draw.

Alternatively outside the sufficient record-width example
but inside the literal price, choose

    k=2^(2 floor((floor(b/64)-3v-4)/2)).

Then W/(32 T^3)<=k<=W/(16 T^3) eventually, so the same
two scans still cost O(M/T) up to polynomial factors.
Now E wt(e f)<=64 M Rbase T^5/W. The rank-code proof,
ordinary parameter checks and exponential tail estimate
are otherwise unchanged. The residual is small even
by this more generous price, but I have not paid (8)
and the joint rank-code change at either scale.

**First gap:** an actual simultaneous transport of the
two fields in Section 4, or a different issuer, within
the constant Q228 budget with the stipulated full context.
The facts that the original reader is exact and that an
alternate proof read has sparse errors do not establish it.
In particular a list repairing one of two different reads
could itself differ. The conditional scalar length and
outer dependencies are those in [the audit](selector-audit.md).
No unconditional B or B under the allowed ordinary inputs
has been proved here.

### Anchored reading

The same candidate implements the additional Q228 Section 6
variant at the same price. At encoding only, set the last
coordinate of c to the actual f_(p0)(x) of that list, including
for every companion. Compute it from the supplied factors, D
and z. Nothing is added to the decoder of (5). The separately
issued restoring bit is as in the [audit](selector-audit.md)
Section 5, not a second output of this encoder.

In the full-tape proof substitute

    b*=(z_0+z_1; U[p0]).

Indeed f_(p0)(x_0)+f_(p0)(x_1)=U[p0] and U U[p0]=U,
so H b*=A* B* including at zero selector. The two ordinary
installations can still generate the whole anchored context,
without any ordinary opening. Equations (7)-(9) and the tail
bound hold with the substituted vector and with gamma **for
this new view**. This does not transfer a bound on gamma
between the two experiments. No shared group lookup of
D[p0,:] is introduced at reading time.
