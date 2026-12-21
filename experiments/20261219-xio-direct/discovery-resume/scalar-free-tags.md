# Exact scalar-free tag translation and what can be omitted

21 December 2026 on 146675c with the experiment delta.
[Checkpoint](scalar-free-checkpoint.md), [difference-only
issuer](difference-only.md). Temporary positive branch of
[December B](../plan.md). **Conditional proof of one tag
change; no unrestricted majority result.** No new assumption
and no testing. Feature generation and the separate change
after simulation are outside this calculation.

## 1. Orientation and exact reading

Work over a prime field of order p. Use M addresses, d
features, r output slots; transpose the question so H is
M by d, B has columns P_i^tr and Y is M by r. Thus H B=Y+E.
In the matched instance let

    B' = B - lambda e_t^tr,        S = H lambda.

The simulator must actually know B', not lambda. For example
when U=sum_i Y_i is a feature with selector b_U, take
lambda=sum_i B_i-b_U, S=sum_i E_i and
B'_t=b_U-sum_(i!=t) B_i. An extra genuine helper contributes
its B_0 to both coefficient sums and its Y_0 to U, so it
also contributes E_0 to S; it is not an output slot. Without
such a feature one must supply a different erased fit, or
use the extension in Section 4. Merely knowing Y_t does
not identify B_t.

Let X be a common M by k dictionary. Require the two issuers
to obtain respectively k by r tables Q,Q' such that

    T = H B + X Q = H B' + X Q'.                               (S1)

The table T need not equal Y. For exact compensation take
X Q=-E when available. The [companion note](difference-only.md)
gives other choices, not requiring E_i in the dictionary.
Using a common deterministic section of X on its image we
can assume Q'-Q=delta e_t^tr with X delta=S. More generally
translate each column separately.

In the ordinary group notation [x]=g^x, draw independent
uniform V of size d by 2, R of size k by 2, and W of size
2 by r. Issue only

    [W],  [K]=[B + V W],  [L]=[Q - R W],  C=H V-X R,           (S2)

along with the common H,X descriptions. Here K,L,W are
never needed as plaintext. At (m,i) compute the group
element with exponent

    (H K + X L - C W)_(m,i) = T_(m,i).

Every product has a plaintext factor and this identity
holds for all coins. For bits use the identity test, with
a specified convention for other field entries if applying
a subsequent vote. No group decoding of arbitrary field
elements. Compare this with the suggested raw tag: writing
c_i=a b_i+sigma_i, the masked row applied to H minus the
two given columns times b_i,c_i reads

    Y_i + E_i - sigma_i S.

Thus the indicated tag change also moves a residual. A
proof that only realizes a translation of hidden masks
with literally fixed fields has to account for that term.
In (S2) both rows of C are independent of W, including
its hidden programming direction. No -a S in plaintext.

## 2. Ordinary DDH proof

Use only the quantitative ordinary DDH term eta of
[Q62 Section 1](../grid-translation.md) at the enlarged
nonuniform poly(N) size, p>=2^(n^2), poly(n)-bit metadata
and unique encodings. Condition algebraically on all
non-tag data; the data for the comparison must be jointly
generable in the reduction, independently of W,V,R. The
test gets both inputs, t, ordinary public fields and all
common postprocessing. Use the actual public parameter
distribution in every reduction.

Program W by taking w uniform nonzero, a uniform, b a
uniform r-row, and putting

    W_1=b,     W_2=a b + w^(-1) e_t^tr,    v=(-a w,w)^tr.

Then v^tr W=e_t^tr. Replacing the r products by independent
uniform scalars in the exponent gives ordinary W. To change
the i-th, take [a],[b_i] and the third ordinary challenge,
sample all other b entries and all already replaced
products, use [a] for the other genuine products and add
the known offset in the group. Generate [K],[L] using
the sampled V,R and [W]. Produce C directly. This costs
r eta; neither a nor v is used as a scalar by this
reduction. In particular v is not printed.

**Only in the programmed distribution**, couple

    V'=V+lambda v^tr,        R'=R+delta v^tr.

This preserves uniform independent masks at fixed W,v.
The tag corrections to K and L cancel those of B and Q
respectively, and C is fixed by H lambda=X delta. Undo
programming on the second side. The whole change costs
2 r eta per matched projection in the ideal field model.
Equality of the coupled fields, not just of their reads,
is essential. The simulator samples ordinary masks using
only its B',Q'. No shift, missing private coefficient,
or scalar response from a challenge is needed there.
Bound all field and nonzero-field draws by reducing
ceil(log2 p)+2n^2 fair bits, with total error at most
poly(N) 2^(-2n^2) including simulations. All draws
remain correct algebraically. Polynomially many projections
and calls use the corresponding telescope with fresh masks.
If the match is exceptional, use its failure probability
as an extra charge, not as conditioning on challenge data.

## 3. Price and scope

The new fields are 2r+(d+k)r group elements and 2M
plaintext field entries. In particular take X block
diagonal, with k_g columns on each public block g, and
k=sum k_g. A read uses d+k_g+2 selected powers if H is
dense on this address. There is one V and one W across
all blocks: X_g delta_g need not be the restriction of
an H-column combination supported on just g. This is
an aggregate, not a separate per-block change. The
dictionary, location routing, all powers and physical
copies must also be priced. For X=H combine K+L in
group form. For a common unconditional target T in
(S1) there is also a deterministic solution: choose
the same linear section of [H | X] for each column
of T and print its coefficients. It has no DDH term.
These are field-record statements, not an assumption
that a single group operation or dense field product
has unit price in the five-state reader.

## 4. No aggregate feature needed for the coset rule

One can always set B'_t=0, leave the other columns alone
and take X=H. Now S=H B_t rather than the sum of errors.
Only the **Real** word needs to be a good witness to
choose a nearby common T from the two equal cosets. If
using the small aggregate instead, there is another
option when U is available as a separate public column
but not a coordinate of H: append it with zero coefficient
in the Real data and use the selector construction of
Section 1. Pay for that column. Do not gratuitously
publish a function of unavailable answers. In all cases
the remaining question is the utility and common
computability of T, not the tag translation.
