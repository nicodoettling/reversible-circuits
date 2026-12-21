# One-strip checkpoint

21 December 2026 on 146675c with direct drafts.
[Q224](../strip-interpolation.md), [review](q224-audit.md).
Drop the second strip and the quadratic lift. In each tile
of a supplied factor expression A B keep the columns J of
size q, put K0 equal to the other columns, and write
V=B[:,J], Z=B[:,K0]. Use a local linear extension S with
V S=Z. The read on the other columns is

    (H c)[:,K0] + (P+(H c)[:,J]) S,

where P=Y[:,J] is common. It is affine separately in c
and S, with the original c, and P itself answers on J.
The simultaneous extension equation simply stacks the
two supplied V and the two supplied Z. Only the right
rank event is needed. A common solution can be sampled
first on the joint proof tape and independent right-inverse
changes of rank <=d per tile give the two correct uniform
marginals. The algorithm uses its own supplied packet only.

The pending problem is to exploit this joint structure
without disclosing the simultaneous extension or assuming
that a vertical-constant publisher is also constant on
the horizontal move. No testing or private inference.
