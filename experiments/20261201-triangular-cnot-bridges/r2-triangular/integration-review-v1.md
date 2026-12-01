# R2 final integration audit I1

Accept the integration in coordinator/integrated-theorem-v1.md, SHA-256
f220e6cc68a8f106bd9dd418ecd3b556f02a0ff7a117dca1b3bb2b4e01a59390,
and the public dispatcher bridge_sampler.py, SHA-256
4980658cf775323a8721f4847ad5b948c295f16a4cdcc572da31455966b12d77.
This is a same-model source and mathematical review of their composition,
using the versioned D1, F1, E1, P1–P3 and sparse/elementary component results.
No further mathematical job was run for this review.

For fixed first skeleton s in the exact mode, conditional mass p_s of the
identity equals c=2^{1−N} on good s. On every s the remaining suffix has
an independent unit-accuracy layout. Fix the revealed letters on both sides
of that second layout and any specific first-block orientations. There is a
single required second-block endpoint. With B its probability is at most
c plus iid deficiency probability, bounded by 2c. With F the absolute
pointwise bound conditional on the second skeleton is c times 2^D. The
second skeleton still has its original iid law under this exterior fixing,
so averaging gives c exp(1/128)<2c. Consequently p_s<=2c before averaging
its remaining choices. On first-block deficiency, the midpoint counter
costs poly(n,L) 2^{(N+1)t}. With a=(N+1)t the first F layout has deficiency
probability <=2^{-a−5}; the first B bound is smaller. Each pairing among
the two possible first and second layouts therefore meets both the
typical-cost bound and the pointwise accept/reject envelope. The executable
calls exact_trial with the actual selected first layout and leaves all
remaining letters free in its tokenization. A second layout is needed only
as an existence proof for its probability bound; it need not be materialized
inside the exact-trial kernel.

For the precision-independent strict branch the only numerical requirement
of its doubling race is b<=1/8 for an iid block, which each potential unit
layout satisfies. The dispatcher passes precisely that unit layout to
_sample_layout. Its number of blocks N−1 produces the requisite multiplier
2^{N−1}=1/c. Both single-layout choices use the appropriate sample_dense
or sample_front call; their eligibility comparisons select a smaller
sufficient threshold, with ties in favor of B. Exact sparse and star
dispatchers use the version-2 guarded-counter modules. The binary-fraction
input is promised valid as in I1.

For the simultaneous bound, write K=(k−1)(k+40k²)≤41 n³ and X=1024 n⁶.
The strict threshold is at most (N−1)K(k+7)≤123 n⁶<X for n≥3.
The exact two-block threshold is at most K(2k+13+(N+1)t). At X,
log₂ X+1=11+6 log₂ n≤10n for integers n≥3 (even log₂ n≤n suffices
since 11≤4n). Also 2k+13=2n+11≤6n and N+1≤n². The ratio of this
sufficient length to X is at most (410+246/n²)/1024<1. For real
L≥X both the constant-over-L term and (log₂ L+1)/L decrease, and
ceil(log₂ L)≤log₂ L+1, proving the same inequality at every larger L.
This establishes both guarantees on every even L≥X, uniformly in requested
precision. Exact mode has almost-sure termination, polynomial expected
bit time and worst-case polynomial workspace; strict mode has worst-case
polynomial bit time and returns a genuine identity on every tape. The
uncovered all-length problem remains open.
