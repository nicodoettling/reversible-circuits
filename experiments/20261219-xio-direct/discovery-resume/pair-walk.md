# One bit per layer with an exact parallel implementation

21 December 2026 on 146675c with direct drafts.
[Q215 audit](xor-slice-audit.md), [Q215](../xor-slice.md),
[Q134](../component-probes.md), [contract](../plan.md).

**Conditional alternative to Q215 Section 6, not an issuer.**
Change the check itself. This saves the 2^t source factor,
not the need to issue a compared word. In this note use the
audit's parameters, gates and orientation. Assume the separate
ordinary cover and the average slice guarantee (215.2) with
the replacement action below. The unmodified pointwise task
on this new action would again give both supplies.

For the current law choose a separating row a, and if needed
use a common output basis change as in the audit so that the
queried source has first bit f=a P. Let P0 denote that source's
permutation. Use two banks of 2^t labels in each high row u,
with zero other low bits. Start the checked input in bank zero
at z=0. Sample independent uniform (b_i,c_i,v_i) with v_i a
t-bit vector. Each layer updates both banks identically.
When v_i!=0, choose its first nonzero coordinate l and put

    D_i z=z+z_l v_i,       x_i(z)=(u+b_i,c_i+D_i z),
    z <- z + v_i f(x_i(z)).

Embed the t-bit difference in the low r bits. At v_i=0
take D_i=identity and the layer to be identity. The two
endpoints of each pair read the SAME x_i(z). Therefore each
layer is an involution. Outside the banks do nothing. Finish
with P0. This is not the fixed-address XOR in (215.1).

**Actual private spelling.** In label coordinates (D_i z,z_l)
omit the redundant zero bit of D_i z. Use u and those t-1
bits as context. The map into the source at x_i(z) is affine
injective on this context. On the other r-t+1>=3 wires the
two banks give exactly two swaps, one per bank at the active
settings. They are two triples with the same predicate. Apply
Q134 twice and undo the linear change. The exact length with
Z any source spelling is

    |Z| + K (|Z|+poly(n)) 2^o(n).

In particular this is 2^(8e+o(e)) for polynomial inputs.
No noninjective call on the pair index was made. This is an
exact n-wire implementation on every state, not just bank zero.

**Mixed endpoint.** Use Q215's acceptances and fair switches
at the addresses of the current path. For fixed u and seed,
average over these coins. On a given pair the distribution
update is the true permutation followed by averaging the
two masses with weight

    lambda=p N sum_y D(x_i(z),y) [a y != f(x_i(z))].

It preserves uniform. The squared distance to uniform drops
by (2 lambda-lambda^2)(m_z-m_(z+v_i))^2/2 on this pair,
where m is the incoming probability vector. Conditional on
the past and v_i, each lambda has mean p c>=p/2 over b_i,c_i,
where c is the separated mass. No independence across pairs
is needed. Averaging the sum of half squared pair differences
over v_i gives half the incoming squared distance: equivalently
average sum_z (m_z-m_(z+v_i))^2/4, also valid at v_i=0.
Thus expected squared distance contracts by 1-p/4 per layer.
The best possible final label probability, even selected after
the whole seed, averages at most

    2^-t + (1-p/4)^(K/2) <= rho/16

eventually by Cauchy-Schwarz, since the initial squared distance
is <=1 and Kp>=16(e+1). The issued word is fixed before the
switch coins. The final P0 is injective.

**One live term.** Use the hybrid with mixed past and true
future. For each u simulate the past once to get z(u).
Write delta(u)=D_i z(u). The current x_i is uniform and
independent of this history conditional on u,v_i, by b_i,c_i.
To test a live x=(u+b_i,w) use the issuer at

    c_i=w+delta(u).

As in Q215 generate all J choices with common other seed
entries. Compare that word's answer at (u,0) against one
of two tabled endpoints: continue from z(u)+v_i j through
the actual suffix and P0 for j=0,1. Choose j=a y for a
proposed output y. The past, delta and these two tables do
not require c_i. For fixed history the substitution for c_i
is a bijection of w. Acceptance and switching therefore give
exactly the p/2 identity in Section 3 of Q215, including
zero drop at v_i=0. Its random-index hybrid applies without
change; the actual selected index need not itself be uniform
conditional on D.

For each fixed delta value multiplex over w with the full
translation by (b_i,w), gated at the original slot, selecting
the word indexed by w+delta. Then choose by delta(u) outside.
The two continuation tables and delta cost H poly(n) per bit.
Even linear multiplexing replicated 2^t times fits Q215's
budget with J(E+1) replaced by 2^t J(E+1) and the existing
H 2^t bound. Thus the same boost, sort, exactness and
comparison conclusion apply. The private word above is a
functional witness, not a way to publish it. The unresolved
step remains a compared issuer even for this modified check.
