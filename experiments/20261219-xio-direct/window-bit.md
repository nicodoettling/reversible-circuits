# Q57. Binary keys, short windows and two constant bounds

20 December 2026. **Author proof of a conditional reduction.**
This supplies [Q56](counter-bit.md) from a one-bit task with
arithmetic modulo a number polynomial in the list length, using
two independent binary keys in the comparison. The input length
of each **public weight** is about half the log of the number of
addresses. This is still a publication problem, not an endorsement
of a new assumption. Use [December B](plan.md), N=2^n, positive
NCT on the given wires, rightmost acts first.

## 1. Sufficient task

Take tau=1/16 and the constants d,D_d,L,p0,p1,K,C1 of Q56 with
that choice. For every p0<=p<=p1 put r=p D_d. Thus
r<=L^(1/512+o(1)). For an explicit size choice set

    beta=1/(16 C1),   w=least power of two >=(1024/beta) sqrt(L r),
    m=2^12 w,         k=log2 m.

Eventually k<p, w>r, and

    k = (log2 L + log2 r)/2 + O(1)
      <= (1/2+1/1024) log2 L + O(log n).                           (57.1)

Use independent fair p-bit strings, one per (address,block), with
L addresses and D_d blocks. Each gives p public k-bit weights by
sliding the k-bit window from the top toward the bottom, padding
with zeroes at the end, not cyclically. Specifically for the
unsigned integer A represented by a string use

    B_j = floor( m ((2^j A mod 2^p)/2^p) ),       0<=j<p.           (57.2)

This gives a public L by r matrix B over Z/m. The weights in one
block are **not independent**. A block of windows determines the
original string by their leading bits.

The only private data are r bits x and one bit a. Use Q56's
price, syntax and bounded generation with public rows B_l and
one additional public m-residue Y_l. One program, one bit b_l
per addressed row, on the whole five-state product.

* **Utility.** With Y an independent uniform vector modulo m,
  x,a,l independent uniform, and fresh coins, require

      E[(-1)^b_l sin(2 pi (B x+aY)_l/m)] >= 1/8.

* **Comparison.** With x,x' independent uniform binary strings
  independent of B, draw independent integer offsets z_l with

      Pr(z_l=j)=(w-|j|)_+^2 / Z,          Z=(2w^3+w)/3,

  and set Y=B(x-x')+z modulo m. Given B,Y,x,x',z compare the
  entire programs for (x,0) and (x',1). Require gap <=beta/2
  at every enlarged nonuniform poly(N) size eventually.
  The publisher receives only its own input, not these two keys.

For instance, high-bit accuracy 7/8 on average suffices for
the utility bound. Indeed a=1 gives a uniform phase,
and for a=0, conditional on x having at least one 1 in the first
position of a block, condition on all other blocks. Within this
one block the sum of the **unrounded** shifts is an odd multiple
of a uniform p-bit fraction, and rounding the individual terms
costs at most p/m turns. Its absolute sine mean is at least
1/2-2 pi p/m. The complementary key event has probability
2^(-D_d). A wrong sign costs at most two.

## 2. Public table generation and utility

Use q=2^p and the parent public A,y and private u,a of Q56.
Make B from A by (57.2) and let x be the concatenated bits of
u in increasing significance per block. Once per public instance
draw independent offsets h of the above law and set

    Y=floor(m y/q)+h     mod m,                                    (57.3)

using standard representatives for the floor. Publish this extra
bank, including h if desired. Use the short program on (x,a)
without further private postprocessing. All fields are fixed
width. Uniform y gives independent uniform Y, including after
fixing h. Keys x are independent uniform on the ordinary input.

For any u, each address admits the identity in real turns modulo one

    (A u)_l/q = (B x)_l/m + sum_j x_j eps_(l,j) / m,

where j now runs over all r positions and the epsilons are the
fractional parts left in (57.2), in [0,1). The extra y floor and
h add a discrepancy bounded by (1+w)/m. Thus the sine in Q56 is
changed by at most 2 pi(r+1+w)/m < 1/16 eventually. Utility
transfers at the stated fixed tau, even with no control over the
errors at individual addresses.

## 3. Simultaneous offset comparison

In the comparison let u'=u-theta. Then u,u' are independent
uniform, hence so are their r-bit encodings x,x'. Put

    Delta_l = floor(m y_l/q) - (B(x-x'))_l       modulo m.

For the proof use the integer lift obtained by subtracting
the two unrounded expansions and using y=A theta+e. Its value
is

    sum_j (x_j-x'_j) eps_(l,j) + m e_l/q - frac(m y_l/q).

The right side is an integer; it can differ from the displayed
modular formula by whole multiples of m. The final two terms
together have magnitude <=2 eventually, since Q56 has
H_d/q <= 2^(-n^2/2). At fixed A the first sum has mean zero
and second moment <=r/2 by the independent pairs of binary bits.
No independence between addresses or between windows is needed.
In particular E sum_l Delta_l^2 <= L(r+8).

For ideal offsets write p_j=(w-|j|)_+^2/Z. The sum of squares
of the differences of the square roots under a one-unit
translation is 2w/Z <= 3/w^2. By the triangle inequality a
shift by an integer t has squared-root-vector distance squared
<=3 t^2/w^2. For products the squared distance is at most the
sum of the individual ones: the inner products of the nonnegative
unit vectors multiply. Total variation is at most the distance
of the square roots by Cauchy-Schwarz, and reduction modulo m
does not increase variation. Thus the **whole** offset vector
conditional on the fixed operands can be translated by Delta,
with average cost at most

    sqrt(3 L(r+8))/w < beta/8.                                     (57.4)

This is why the width needs sqrt(L r) instead of the linear
union-bound width L r. The proof uses the distribution of
the **supplied** keys for this moment estimate, not the outcome
of any algorithm on hidden data.

For each side replace z=h+Delta mod m by an independent vector
with law p reduced modulo m, setting h=z-Delta modulo m in
the context. Then (57.3) is exactly the comparison column of
Section 1. Given the challenge records, reconstruct A by leading
bits, u,u' from their binary expansions and theta=u-u'. Draw
the original e independently, compute y=A theta+e and the
public h by subtraction. This simulation is exact for the
replaced law, including the revealed h. Use h as full residues
in intermediate contexts, not signed values limited by the
honest cap. No issuance sign or private coin is used. Every
other call under the same bank is regenerated with the actual
supplied B,Y. The total comparison cost is at most beta/2
plus twice (57.4) and the bounded sampling errors, hence <=beta.

## 4. Costs and remaining obligation

For actual generation a bounded sampler can use n^2 fair bits
to approximate the cumulative distribution at multiples of
2^(-n^2), rounding down the endpoints and using the first
interval containing the draw. The error over all addresses is
<=2 L w 2^(-n^2), negligible in N. Computing endpoints by a
finite scan has bounded poly(N) cost; the formulas for Z and
the squares are integral. The ideal comparison in Section 1
can equivalently be charged this extra error if a bounded
dyadic sampler is used there. Publish the resulting residues,
not the implementation's raw sampling tape. If a tape is
explicitly retained one may instead fix the public data to
the residues alone in all outer records: no subsequent
computation needs the tape.

Store the additional fields at the corresponding Q56 public
node, not separately per private key. The public position of
every window bit is fixed, and each h,Y field is shared. As in
[the Q55 audit](binary-route/counters.md) Section 3, lookups
are indexed by the original address after composing the public
translations. The extra polynomial number of bits per block
and the 2^O(log^2 n) node count preserve the Q56 length
accounting and fixed power saving. No arithmetic with the
original large modulus is required **inside this leaf**.
The parent still uses it. The price requirement here remains
L^(1-gamma) 2^o(n), not merely polynomial in the number of
weights.

**Gap.** The short issuer for these sliding sums remains open.
What has been proved is that these two constant bounds on
this specific distribution suffice; neither statistical
agreement of the target phases nor ordinary computation of
their high bits gives the comparison of all instructions.
