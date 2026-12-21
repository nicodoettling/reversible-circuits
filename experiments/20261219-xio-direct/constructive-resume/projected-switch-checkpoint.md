# Q229 checkpoint: generating all the original packets from projected ones

Role 2 on 146675c with direct drafts. [Q228 audit](selector-audit.md),
[ordinary installations](selector-panels.md), [Q160](../fair-tiles.md).
**Proved forward context lemma**, not a comparison of the two new
messages. Based on the proposed raw-lane variant; applies even when
the displayed bases themselves are part of the output.

## 1. Scope

Work over F2 with Q228's l=T^2, T=2^floor(b/65536),
d=l Rbase, s=2d, m=M/W^2 tiles, W=2^floor(b/64), p=k+s<W,
and the independent ordinary dimension k from selector-panels
(e.g. k=T^4/4 eventually). Let delta=1/sqrt(k). Each tile has
all s raw left columns A and s raw right rows B of the two ordered
lists. They are fair and independent of each other and of the
switches, including disabled lanes. Keep the switches as a separate
diagonal, with constant ones on original lanes. Do not mask A
before the following installation.

As in selector-panels, compare fair bases to the following law
one column or row at a time, independently between tiles:

    G'=[G0 | A + G0 S + e],    J'=[J0 ; B + T0 J0 + f].

Here S is k by s, T0 is s by k, fair independent, e and f iid
rate-delta entries, all independent of raw data and base matrices.
Apply a private change of basis to **all** hybrids:

    G=G' C,       J=E J',

with C,E independent uniform in GL(p,2) on every tile, independent
of everything above. Only G,J are used downstream, including to
choose all projection maps, make any D tables, run group setup
and regenerate companions. No part of C,E,G',J' is also issued.
At the fair endpoint this is the original exact iid setup. The
ordinary embedding never requests S,T0 or noise on a supplied
ordinary column or row. It applies the private change to the matrix
made with the response, using just its own independent coins.
The preceding comparison costs <=2 m s eta per side in Boolean gap
before finite sampling charges, with the same ordinary eta as in
selector-panels Section 3.

For uniform GL in this embedding, take the first invertible of
n^3 fair square draws or use the identity. The probability of
invertibility is product_(i=1)^p (1-2^(-i)) >=1/4: after i=1
bound the remaining product below by one minus the remaining sum.
Hence <=2m (3/4)^(n^3) TV loss per fully programmed endpoint. Use
the same bounded algorithm throughout the hybrids, then compare
to perfect mixing only at the two ends of the middle comparison.
No rejection is needed in the actual publisher.

## 2. The context lemma

Let L,R be deterministic full-rank quotient maps of dimensions
(W-p) by W and W by (W-p) with L G=0 and J R=0. Allow dependence
on all displayed bases, not on programmed noise or private
unrotated bases. Assume full rank of G,J for this paragraph.
Given just

    G, J,   Abar=L e,   Bbar=f R,

plus the other independent inputs, generate the full raw columns
and rows as **fresh independent uniform lifts** of Abar,Bbar.
Specifically choose right and left sections i,j with L i=I,
j R=I, and use

    A_new=i Abar + G Z,       B_new=Bbar j + Z' J,

for fresh independent fair p by s and s by p matrices Z,Z'.
No sparse tape or original basis is needed in this generation.
Over all tiles the resulting joint law, including the displayed
inputs and arbitrary common processing, differs from the perfect
mixing law by <=2m 2^(-k) in TV, plus at most 2m 2^(p-W) if
deficiencies of G,J are charged separately. Use any fixed total
convention on deficient tapes when applying the latter bound.

**Proof.** The translations by A,B in the programmed experiment
make G',J' independent fair even given S,T0,e,f, switches and all
unrelated coins. This statement does not also condition on the
two raw lists, U, or the answers. Thus one may first sample
G,J fair independent of C,E and all these translation tapes. In
that order the actual joint law has

    A=e + G C^(-1) [S;I_s],     B=f + [T0 | I_s] E^(-1) J.

For every fixed S,T0 the indicated coefficient arrays are uniform
full-column and full-row rank respectively, independent of G,J,e,f
and of each other. Indeed every ordered independent frame has
the same number of extensions to a basis. Fresh fair arrays have
these laws conditioned on the two ranks. The probability of
failure for one is <=(2^s-1)2^(-p) by summing over nonzero
combinations. Replace both arrays on every tile at the stated
TV cost. For fixed e the resulting A is uniform on the fiber of
L e, since im G=ker L; the row argument for f is identical.
Thus their joint law depends only on the two projected arrays,
which proves the given sampler. Rank failures for a fair W by p
matrix cost <=2^(p-W) by the same calculation. There is no
conditioning of an ordinary decision input in this proof.

One can also supply Dbar=L D R in place of D, per tile per
dictionary column, where D is independent uniform and the same
base is shared by the entire invocation. Conditional on the
quotient maps this is a uniform smaller dictionary. Given Dbar,
for each tile and column sample an independent fair W by W
matrix X and set

    D_new=X + i (Dbar + L X R) j.

This has exactly the uniform fiber law by linearity and
surjectivity. Use that single lift at every use of D. Sample
the other independent seeds, switches and packet bits or carry
them from the smaller experiment. Form the original selected
tables, complement data, companion inputs and other groups from
these actual newly generated inputs; they are not independent
auxiliaries glued to a prescribed original U. The comparison
must include the projected lists and the corresponding common
data, and the reduced encoder must depend only on its specified
reduced inputs. A private setup's same-group companion ciphertexts
must still come from that setup. These steps generate an entire
context by sampling; none takes a response and seeks its private
data.

**Limit.** This does not give a new projected encoder, an
independent-error premise for it, or a comparison conditioned on
a fixed full context. Absolute Boolean costs from converting two
endpoints are twice the one-endpoint bounds; a utility event at
one endpoint costs just its own conversion. The full B contract
and further requirements are as in the Q228 audit.
