# Role 2 checkpoint: transfer into a reservoir of fresh products

On 146675c with direct drafts, [contract](../plan.md),
[Q165](../one-relation.md), [live factors](live-factors.md).
Constructive work in progress, **not an unrestricted result**.
No new assumption. I am returning to the actual omitted-packet
publisher, not Q206's word search.

The shared column in Q165 makes it enough to transfer sum e f over
all packets at the same time. The old one-sided move to f+xi left
sum e xi with an inner factor. Use two new arrays with small columns
and rows u,v drawn **even on omitted packets**. Form the one extra
table X=sum u v, with all packets in the sum. At a live position
the left and right controls have private small reads e+u and f+v;
at a sleeping position they have reads u and v. Then

    e (f+v) + (e+u) (-v) + u v = e f.

The active marks for a direct reading are -e and v; those on a
replacement composed with a minus sign are e and -v. No X correction
is needed for utility. A small coefficient on X is absorbed only
in the proof. All factors are matrices on a tile; no extension of
a binary equality to an integer equality is used.

In the fully populated middle the marked transfer of live-factors
works for both axes at once, with X as an extra low control. At
inactive installation both auxiliary arrays initially have zero
marks. The two auxiliary changes are translations of masked arrays,
**not** changes to uniform if X is retained. They come after installing
the inner responses and before moving marks. The opposite order is
needed at erasure. In particular the sampler at an omission makes X
without accessing either omitted factor, and the inner ordinary
changes need no challenge coins.

The remaining price is for translating a freshly masked array by a
small known vector with its actual noise participating in X. I am
checking how far independent ordinary changes go on these releases.
A bound for the unprotected marginal is not a bound for this step.
See the follow-up for parameters, exact whole-output costs and limits.
