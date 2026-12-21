# Q230 checkpoint: simultaneous linear votes in the existing key

Role 2 on 146675c with direct drafts.
[Q230](../uniform-headers.md) Section 1, [Q229](../projected-switch.md),
[ordinary binary input](omission.md) Section 1. **Proved programming
step on complete proof tapes. Not a publisher comparison.**

Use either Q230 law. Keep its dummy events and let the s=l+1
independent header columns on success be H. There are l=T^2
independent full answers y_j (identify 1 with 0), each of length
B=m'w^2. The public B by q matrix E is fair subject to E H
equal to the specified columns y_j+f_j. Both original messages,
all companions, all their tapes, E and all y's are retained.
The algorithm only receives its prescribed inputs. Work over F2.

One can put a bank of short linear votes for **all** selected
answers into the existing q columns, paying only ordinary
comparisons for any bounded procedure not using the vote secrets.
No extra B-row control is needed even for l>T. The votes in the
middle are on generated proof tapes. They are not furnished to an
ordinary comparison and cannot be requested at actual setup.

## Proof

Take L=2n+1 and k=2^(2 floor(b/32)), delta=k^(-1/2), b=ceil(h/2)
as in Q228. Thus k=2^(b/16+O(1)), k+l L+s<=q eventually,
B,N<=k^O(1), delta dyadic. Complete H to a basis

    [H | D | U | rest]

of F2^q using first available coordinate vectors, with k columns
in D and l L columns in U indexed by (j,a), a=1,...,L, j
ranging over distinct answers. This uses the sampled headers
only in the proof. Draw y's and factors first. In these coordinates
E D=A is an independent fair B by k matrix; E U and the remaining
free images are also independent fair. Retain the stipulated E H
and fill the free images. Instead of the free fair E U columns
install

    E U_(j,a) = A x_(j,a) + e_(j,a) + y_j                    (1)

with independent fair k-bit x's and independent rate-delta
error bits. Every other image of E in this basis is unchanged.
The resulting E in the original coordinates is given to all
algorithms, not the proof basis as extra application data.

The full observable law changes by <=l L eta on a Boolean test,
where eta is the independent ordinary decision gap on B samples
at dimension k and the enlarged nonuniform sizes. For one column
use the given matrix for A, add the already sampled y_j to the
response and generate every earlier installation on A from fresh
own coins. Give all original inputs to the test and run any
specified setup, private encodings and checks on the actual E.
There is no conditioning of the ordinary sample or use of the
challenge secret or error. The y's here can be sampled before
E jointly, not just for the designated messages. Even a single
A shared by every installation suffices.

On the completely generated tape put r_(j,a)=U_(j,a)+D x_(j,a).
Then E r_(j,a)=y_j+e_(j,a). At any cell the probability that
the majority of L votes for its label is wrong is at most
2^L delta^(n+1) by the union bound. Over the whole bank the
cost is <= l B 2^L delta^(n+1)=2^(-Omega(n^2)). If desired,
on this rare event set all e's to zero and remake E by (1).
This is a coupling of **fully generated** laws after the ordinary
steps, never a rule applied to a supplied response. The revised
bank is exact on every good-header tape. For two applications
charge twice the sum of the ordinary cost and this tail.
A single vote per label also suffices for a small address-error
budget if one retains that error rather than demanding exactness.

One row of the formal middle read uses L q bits of coefficients.
Each addressed E parity has the single-selector implementation
of Q230 Section 5 with O(K) global options. Majority can be
implemented with polynomial copies by summing L bits with
constant-depth three-to-two adders for O(log L) layers and a
final ripple sum of two O(log L)-bit words, then comparing to n.
Unfolding binary gates costs 2^O(log L). Thus the votes fit
poly(n) K global and poly(n) group occurrences per row, even
with fixed schedule and padding. No full vector y_j is a
reader input.

The selected pair uses literally the same r_(0,a). A proof
which replaces the actual message by its voting headers on
both sides would therefore have a common middle. But neither
endpoint knows the r's, and the column replacements above
do not allow issuing them. The next issue is whether an actual
compact publication can reach a common middle using only
available fields during (1). No alias is recovered from E.
