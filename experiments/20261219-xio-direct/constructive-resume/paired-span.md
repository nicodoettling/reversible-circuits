# Single-row publication using a space of products

Role 2 on 146675c with direct drafts.
[Q239 audit](q239-audit.md), [Q239](../one-multiplexer.md)
Section 2, [Q240](../alternating-side.md), [ordinary convention](
omission.md) Section 1. **Partial, not a proof of comparison B.**
I get a one-witness printer, a paid inactive change in each
direction and a literal comparison for the joint envelopes
in the middle. The joint envelopes are not yet paid for. I
use no assertion about security with additional openings.

Keep the full contract and exclusion list of [plan](../plan.md).
Here M=2^(b+o(n)), d=3M/W, W=2^floor(b/64), l=T^2,
T=2^floor(b/65536), delta=2^(-floor(b/8)), C=2^100,
H=[J|U]. For the target comparison retain both complete
lists, both errors and z, even though each actual call gets
only J,U, its own list and its own error. Do not retain
any private coins below apart from the stated output.

## 1. Full covariance at a fixed public space

Let D be a short list of vectors of length d. Let F be a
short list of sparse **address** vectors of length M.
The public map on coefficients is

    L_(D,F)(r,h,m) = sum_g (J D_g) .* (J r_g) + H h + F m,     (1)

with one arbitrary d-vector r_g per column. A fixed
normalizer N subtracts kernel combinations to leave only
the first independent columns of the binary linear map.
For each formal generator compute its coordinates on the
chosen columns in preprocessing and extend linearly to a
supplied expression. Hence L N=L and N is constant on
every fiber, even at deficient rank. The normalizer and
its pivot choices use only D,F,J,U and fixed ordering,
not the answer as a means of obtaining private data.

Here is the useful algebra at fixed D. Write pi for the
abstract quotient of the d-dimensional vector space by
span(D), represented using any fixed basis. A symmetric
zero-diagonal matrix L0 of a supplied quadratic form
satisfies

    pi L0 pi^tr=0                                             (2)

if and only if it is a sum of D_g r_g^tr+r_g D_g^tr.
In a basis starting with independent D columns the
lower-right block must be zero. Every remaining off-diagonal
entry meets a D column. Assign each such pair once to one
of its incident D columns; this gives the stated expression
after transforming back. The converse follows by projection.
Repeated and zero generators need not be used. Thus the
full alternating tensor can move at fixed public space, not
just the order or symplectic basis within a list. A correction
is still needed for the linear terms. If

    L0 = sum_j u_j v_j^tr+v_j u_j^tr,

use the d-vector
sum_j u_j .* v_j + sum_g D_g .* r_g to correct the diagonal
by J. This follows by expanding over the binary address
variables, where the diagonal monomials are linear.

If each of two forms is represented by (1), including its
error and the exact H correction, the two normalized outputs
are identical provided the required P_H images coincide.
This is equality of **all coefficients** for fixed D,F. In
particular, it does not require the two sides' quadratic
polars to agree. For a common H it also suffices to realize
(2) for the *difference*, when an additional common quadratic
offset is available on both sides. The actual procedure
below uses no such offset.

## 2. A positive trial and its utility

Use h0=T^32, rho=h0^(-1/2), n^2-bit precision only if
needed, and two exchangeable positions. At each position
there are a d by h0 fair matrix G, d by l matrix P and
a second d by l matrix Dextra. A position also has one
length-M sparse vector Fextra. For the actual list with
left columns X=[u_1,...,u_l] and right columns v_j, the
populated position is made as follows:

    S uniform h0 by l,  e iid rate rho of shape d by l,
    P=X+G S+e,         Dextra=e,             Fextra=E.          (3)

Here E is the **supplied** error of this list. In the
unpopulated position use a fresh independent fair P,
a fresh independent iid rate-rho Dextra, and a fresh
Fextra of the true marginal of E. Generate the latter
by XOR of 2l independent rate-delta draws at each cell.
Choose the populated position by a fair bit not returned
to the reader. Both G matrices are fresh and independent.

Put the columns of the two G,P,Dextra blocks into D. For
F use the two Fextra vectors. One may use the first
independent columns for both lists in fixed order, keeping
fixed-size padding. Use one fixed ordering in comparisons.
Size the sparse list for each Fextra at M/T addresses,
with deterministic zero replacement if oversized. Use a
total fixed default for the whole call if either overflows.
This event has probability at most

    2 T p_* <= 4 T l delta = o(1)

on the actual comparison, by Markov. It is not necessary
to cap any of the latent e vectors: all d entries fit.

One can mix the generator basis before emission, provided
the transform is chosen on available inputs and applied
also to the coefficient records. For a concrete order-free
version use a fixed reduced column basis of D with zeros
appended to the physical length. The span of F is kept
by the two sorted sparse supports; ties use the same
deterministic convention. Sorting does not assert any
statistical independence of the supports.

To prepare (1), before any basis change put v_j against
column j of P and against column j of Dextra in the
populated position, and sum_j S_(t,j) v_j against
column t of that G. This gives B(X) by (3). Insert E
using that Fextra coordinate. Use h=c_H(B(X)+E).
Thus the image is **exactly** P_H(B(X)+E). Transport
the supplied expression to the selected bases and apply
N to the entire coefficient tuple, not separately to the
parts. Release only the selected generating fields, the
normalized coefficients and the deterministic reader or
default. Do not publish the position, the unnormalized
tuple, or the pre-basis data as extra fields.

This is an actual one-input calculation with no side bit.
It has zero errors except at its bounded default. Its
honest overflow probability is eventually <=1/(256 C).
With at most 2h0+4l columns of D, all the J-products,
their coefficient parities, the H term and the sparse
address lists cost

    poly(n) ((2h0+4l+1)d + M/T) <= poly(n) M/T

global options. Only a constant number of U uses is
required up to polynomial copies. These are row-specific
coefficient vectors, not privately chosen group controls.
All J columns remain common across the I physical rows.
Private determination of normalizers, changes of basis
and pivot coefficients is bounded poly(N) binary arithmetic.
The exact outer fallback is the one in Q238, not a
claim that every possible E fits the sparse list cap.

## 3. Paid operations and what is missing

Use a common random permutation of positions in the proof.
At side zero install the other list X1 in its P field by
l independent ordinary binary changes at dimension h0,
d samples, rate rho. The proof uses the given G and
adds the known corresponding column of X1 to the response.
All other columns use the prescribed laws on this G. The
inactive Dextra,Fextra are still **independent** fresh
draws. No targeted S,e is needed for either the active
expression or the normalizer, even though the entire
output may depend on the challenged P. Keep J,U and
the true joint Q239 context, including the opposite list's
E1, unchanged. Use the reverse operation at side one.
Both directions together cost <=2l eta_d(h0) on Boolean
tests; d,N are bounded by fixed powers of h0. These are
independent ordinary inputs with all postprocessing, not
an ordinary input accompanied by the noise of its own
column.

On the newly generated, genuine two-position tapes,
consider now a proof-only publication in which the
extra generators at **both** positions match their own
(3). This step is **not** furnished by the preceding
ordinary changes. In that publication represent the
given list first at position zero, then instead at
position one. The two sides have exactly the same
literal joint law. Indeed the lists of generators agree,
both alternating tensors are covered by (2), and
B(X0)+E0+B(X1)+E1=U+Jz. Their normalized coefficients
therefore agree. The same overflow events and defaults
occur. This argument works with every dependence of
the paired forms on the public U, not just for
independently resampled summands or average single reads.

The first unpaid operation is **changing the inactive
extra generators**, while keeping the active expression,
all public processing and both original inputs. On the
left these are independent e',E' versus the actual
e_1,E1, and on the right the reverse at position zero.
They change the very space used for the normalization.
The true e of an ordinary response cannot be inserted
when moving its P column by the ordinary proof. Likewise
the algorithm must not assume that it has the absent
list's aggregate E. The joint-envelope comparison is
not an assertion that the envelopes are present in
actual issuance. I do not have a proof of the unpaid
operations; a different representation of the shared
space may be required.

## 4. A smaller algebraic obligation than retaining both errors

For a fixed column space containing the active list
one can vary the choice of opposite generators. On
the full two-position tapes, modulo the columns of
G_1,P_1 the other list's polar is precisely

    sum_j e_1j v_1j^tr+v_1j e_1j^tr

in the quotient, by (3). Only its image under the
remaining quotient matters. For example for any supplied
symmetric l by l binary matrix B, taking the columns of
e_1+V_1 B instead of e_1 still kills this polar, where
V_1 contains the opposite v_1j: the extra two matrix
products cancel. The linear part is corrected exactly
as in Section 1. At the address level the difference
E0+E1 rather than two independent nuisance generators
suffices to transfer the error term if one error
representative is already carried. These are full-tape
identities about a prospective **common** space. They do
not give either inactive datum to the actual algorithms.
No comparison about such correlated generators is assumed,
and this note does not close Q239 or unrestricted B.
