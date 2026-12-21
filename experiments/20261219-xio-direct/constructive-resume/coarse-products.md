# Coarse factors in the single-column printer

Role 2, 146675c with direct drafts. [Checkpoint](one-column-checkpoint.md),
[one-column implementation](product-reservoir.md) Section 7,
[contract](../plan.md). **Partial.** There is an alternative
to the independent M-dimensional pad: make an exact coupling at
coarse resolution on the two factor arrays. One obtains a complete
comparison of the proposed single-record lists and addressed
table and a forward short coefficient **up to a small matrix
product**. That is not the exact coefficient required to invoke
the checksum transfer. The last paragraph of Section 3 explains
why just reducing the rank of the discrepancy in this fashion
does not by itself advance the underlying publication proof.

## 1. Both ordinary changes, including the table

Use the full B scope of the contract (every fixed polynomial
positive n-wire NOT/CNOT/Toffoli source bound, rightmost first,
same wires, all tapes exact, bounded poly(N=2^n) generation,
fixed length Theta(N^(1-eps)), constant eps>0, complete words
and data given both equivalent spellings including unequal lengths,
nonuniform poly(N) tests and poly(N) fresh calls, negligible in N).

Take product-reservoir Section 1 with no packet 0, the actual
packet A,B,z and the bit table Y=AB+D z over F2. Use n1=m W d1,
B0=2^(n^2), B1=2^(3 n^2), q=2^ell and p^2=Delta=q/2 as there.
All products of the W by d1 and d1 by W arrays below are tilewise
over the integers, reduced mod q in the reader. Choose the grid

    L=2^(n^2+4 n+120).

Work eventually so L divides B1/2. For a signed integer x in
the B1-box set k(x)=L floor(x/L)+L/2, including on negative inputs.
For a fresh uniform B1-box entry k(x) and x-k(x) are independent,
the latter uniform in the L-box. Apply k separately to u and v,
giving U,V and residual arrays r=u-U, s=v-V. These uppercase
letters refer to factors only, not the earlier checksum.

Use the same matrices, keys and four panels of product-reservoir
(2) and (3). Include U,V with the public list and include their
left and right columns in the read map. Consider the following
output in the single-record comparison, on both branches:

    list,       b = Delta Y - U V mod q.                       (A)

In the simulated branch Y is the supplied answer. No coefficient
is required of Sim. The comparison can include the entire given
packet and the external context. The law for (A) has gap at most

    2 Ebox(n1,B0) + 2 n1 B0/L.                                (B)

Here Ebox is only the ordinary quantitative term of
[tracks (1)](tracks.md) with its stated nonuniform size and
modulus conversion. No step gives an ordinary comparison a
product of its actual errors.

Indeed sample the first two panels honestly. At each fixed draw
of their own errors e,f couple (2) to the version without e,f
in the second panels. Leave U,V fixed. The sleeping version
uses residuals r+e,s+f to reproduce the actual responses.
Translation of the 2 n1 independent L-boxes costs at most
2 n1 B0/L. Equivalently couple each translated interval on
its intersection and charge the rest; no residual outside the
box is used by a real procedure. All matrices, coarse arrays,
(A) and actual second panels on the common part are identical.
Now erase the first two panels separately as in Section 4 there.
All other draws are available to those reductions. In particular
the same coupling works unconditionally over the earlier
ordinary coins, with no restriction on the success of any
private check. The explicit term is at most 2^(-3n-119)
eventually since n1<=N eventually. This is sufficient slack
for the **constant** leaf budget 1/(128*2^100); it is not
negligible in N. To make that term negligible too, take
L=2^(2 n^2). Honest algorithms at either choice use bounded
fair bits. Neither the final word comparison nor its polynomial
fresh-call bound follows just from (B).

## 2. What can actually be read

In Real, use the known panel secrets to form the following
two linear combinations of the enlarged public lists, with
G,J,C,F and s0,t0,s1,t1 the matrices and secrets of (2):

    a=(P-G s0)-(R-C s1)+U=p A-r,
    b0=(Q-J t0)-(S-F t1)+V=p B-s.

The private coefficient vector for the expression

    a s + p A b0 + Delta D z - U V = b - r s                  (C)

is available by distribution over the displayed terms. In the
last product use the U generator with coefficient -V; both
are public. All terms have the opposite-axis form of (4)
there. No factor is computed from a response. The residual
has integer rank at most d1 per tile (i.e. rank over the
rationals with the stated integral factors) and entry bound
d1 L^2/4, versus an unrestricted table in the previous
padded comparison. It has only 2 n1 short entries in its
private description. The large mixed terms U s and r V
are not in this bound: using both recentred linear combinations
in (C) removes them exactly.

Every true read of (C) and (A) itself is correct by the
open interval (q/4,3q/4), since d1(B1^2+L^2)<q/8 eventually.
For arbitrary Y the simulated (A) has the same margin. But
at the designated position the read vector (C) differs from
(A) by -r s before rounding. For example r=s=1 on one
intersecting pair of entries and zero otherwise gives an
integer unit discrepancy, even if e=f=0. Neither small rank
nor the common decoded bit allows one to pass (C) through
the deterministic representative (7)-(8) as a witness for
(A).

Both extra factor arrays take 2 n1 residues per record.
For the T records the enlarged lists have inner size
T d1(2(d+1)+1) per axis, still <=T^8 eventually. The
literal tile price remains poly(n)(M/W) T^(184/5), the D
price poly(n) k_b^(23/5), and one summed control takes
poly(n) g subbank choices at g=T^2. The two width choices
above are polynomial-bit. The cost fits the scalar bound of
product-reservoir Section 6 **if** the exact assembly step
is supplied; no reader in this note has been given a free
second full table or free access to the private factors.

## 3. Equivalence check and limit

It is important to compare (A) to a simpler use of just the
first two honest panels. Those two already give

    (P-G s0)(-f) + p A(Q-J t0) + Delta D z - U V = b - e f.

In fact the proposed comparison (A) alone is also paid with
no second panels, no U,V, and b=Delta Y by the same two
ordinary changes. In that case the error of the genuine
coefficient is -e f. Thus a promise merely of *one small
low-rank discrepancy* alongside a fully comparable output
is available already. I would not use that promise as a
replacement for an exact single-column construction.

The extra algebraic freedom in the two-stage version is that
the **same** public lists and same b admit every forward
approximation

    b - r' s',   r'=-e+(r+e)D1,   s'=-f+D2(s+f),              (D)

with arbitrary d1 by d1 integer mixing matrices D1,D2 per
tile. Indeed p A-r'=(P-G s0)+(a-(P-G s0))D1 and
p B-s'=(Q-J t0)+D2(b0-(Q-J t0)). Distribute
these combinations in (C) with s' in place of s. Only
bounded polynomial-bit choices are meant; the read error
must be rechecked if used directly. In particular independent
per-lane choices from the two arrays have the original bound.
One may mix across the lanes even though they have different
plaintext factors, because the two copies have identical
plaintext **before** taking the matrix difference.

More generally, with any independent choice of multipliers
on **each opposite-axis coefficient**, the terms
(r+e) times an arbitrary right coefficient and an arbitrary
left coefficient times (s+f) are available from the two public
lists with supplied witnesses. This follows by subtracting
the two linear combinations for the same plaintext. It is an
actual exact correction for those terms, not an ordinary
comparison of the error arrays. It leaves the part bilinear
in the two original errors. I have no general way to cancel
that last part with the same observation law and price.
This attempt is consequently not a solution of (9) or B.
