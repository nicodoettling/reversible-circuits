# Q161 peer audit: weak pool on the full Q160 law

Role 2, 21 December 2026 on 146675c with shared drafts.
[Q161](../weak-pool.md), [Q160](../fair-tiles.md),
[Q159 audit](balanced-audit.md), [cycle audit](rank-transfer.md),
[plan](../plan.md). **Keep as a conditional transfer.** No
blocking error under the specified no-private-shared-state
and simultaneous control conventions. The average vote and
full literal comparison are still construction obligations.

## 1. Conditions worth making explicit

* Common setup must be available to the one-vote hybrid test
  to the extent needed for **every** peer it has to regenerate.
  For example, take public common coins and deterministic tables
  from them and D',U', or independent setup draws per group
  with all within-group uses through the supplied setup. If
  fresh global tables on D' use coins reused to build tables in
  other groups with different U', include the common coins in
  the comparison or give the corresponding conditional sampler.
  A marginal of the designated group's public setup alone would
  not justify reusing an undisclosed random tape elsewhere.
  I read Sections 1 and 5 as requiring the former interface.
* A list followed by calibration is valid when the literal
  comparison includes the list and any fields used in the
  choice. The chosen reader and all emitted labels/actions must
  be charged. An arbitrary fresh address table selected separately
  at every slot is not a common group control. A polynomial-size
  list privately evaluated at issuance need not be printed.
* In the last observation on a random vote the 1/sqrt(M) bound
  applies to signs independent of the requested table and
  pairwise uncorrelated across addresses (iid fair signs suffice).
  Marginal unbiasedness by itself is not that second moment.
  This observation is not used in the reduction.

## 2. Distribution at a fixed designation

Use b=ceil(h/2) for n/4<=h<=n-3, I=2^(h-b), J=2^b,
M=EL_frame, W=2^floor(b/64), k_b=2^(2 floor(b/8)),
v=floor(b/65536), T=2^v, B=2^(2 floor(v/8)),
t=T/B, r_*=t^3, g_*=t^2, k_*=k_b/B, h0=n^2.
The two matrices at a nonneighbor stop are counted separately
per vertex, not globally independent on the seven-cycle.
For any prescribed incoming G the marginal at one vertex
has two independent matrices of width k_*; its private port
columns are independently uniform after (D2), with the full
independent triples of (160.1) attached. The prescribed
dictionary d<=2^(b/5+o(n)) still fits since
log2 k_* >= b/4-2-v/4. The number k_* is a power of four and
W^2/sqrt(k_*) decays exponentially. Thus the same bounded Q160
ordinary change at its **new** dimension has the right interface.
Its genuine factor law uses h0, not k_*, for the switches.

For a fixed actual i, A_i and B_i partition the 2t packets
into disjoint lists of t. The two concatenations of factor
arguments are independent uniform with widths t R2 and 2t h0
on each side. In particular keep every bit on both sides
of a zero switch. Their independence includes z_* (the total
of the 2t supplied private vector pairs), and D_* has its
uniform marginal. This is independence within *one fixed
designation's block*, not across all i or conditional on
other presentations of those packets.

For a fixed p and XOR address permutation pi, the genuine
block and the B-1 independent padding blocks have the same
product law. pi preserves the law: on the standard binary
layout it acts by the tile permutation and separate row
and column permutations. Permute c by tile, not by an extra
choice per cell. Concatenation is a permutation of the fair
bits of the two kinds of arrays. D' and z' have width 2k_b.
U' has exactly (161.1), since the D'z' term is the sum of
the transported block contributions. Thus the comparison
input has the same law at **each** p,pi. This is why a test
receiving a fresh full challenge may draw p,pi afterwards
independently, undo the address permutation and split the
prescribed blocks. There is no guessing loss. This would
not permit giving p or a padding flag to K.

## 3. Calibration and restoration

Write A for the transported sum of the **first** padding
products. At the actual position p the first-list value is
G_i=V_i+U0, differing from its first-list factor product
by D_* z_A. Hence

    G'=pi(G_i)+A = F(expanded first input) + D' j_p(z_A),

where j_p inserts the vector at p with zeros elsewhere.
Consequently P_(H')(G') is exactly the same requested Y
on either side, also when the second input is used in
**every** block. Use G', not the supplied side's product,
for the external coefficient. With a calibrated vote V,
the restored bit XOR V_i(m) equals

    V(pi(m)) + (H' c_(H')(G'))(pi(m)) + A(pi(m))
             + U0(m) + V_i(m)
       = V(pi(m)) + P_(H')(G')(pi(m)).

This identity precedes averaging. It removes both U0 and
the extra private vector z_A from the correctness sign.
There is no need to have z_A to apply the external operation.
It also shows that a deterministic global flip according
to the better of V and its complement has mean sign exactly

    E | M^(-1) sum_m (-1)^(V(m)+Y(m)) |,

with deterministic ties. This is not an absolute value
*after* taking the input expectation. A best choice from
a supplied list has the analogous maximum inside the
expectation. Calibration uses the entire common Y; it
cannot use unissued private state of the particular input
to orient the vote.

## 4. Conditioning for accuracy

For a fixed enlarged address u let f_u be the conditional
expectation of its calibrated sign given the B normally
ordered blocks, integrating the fresh setup and K coins.
It is in [-1,1]. For independent blocks, its centered
single-block conditional means d_l(w_l) are orthogonal,
and their inner products with f_u equal their squared
norms. Thus sum_l ||d_l||_2^2<=1. Evaluating all d_l on
the **same** argument w gives by Cauchy-Schwarz

    E_w (B^(-1) sum_l d_l(w))^2 <= 1/B.

No exchangeability of K is used. At fixed original address m
and fixed pi take u=pi(m) and use w transformed by pi; it has
the same law. Average over fresh p before squaring, and over
pi by Jensen. The average of the constant terms is the mean
over all addresses, since pi(m) is uniform. Thus (161.6) follows
also for non-equivariant sections and non-equivariant readers.

Conditioning on the whole base group and D_* is legitimate:
the restored sign uses only that designation's w and the
fresh vote randomness, since the cancellation was pointwise.
Other slots can share a vote's setup, p, pi and padding; these
are refreshed across votes. At mean a>=mu, second moments
give bad conditional means with probability <=4/(B mu^2).
On the rest the independent bounded signs give majority
error <=exp(-L mu^2/8), counting ties adversely. Markov
at cap M/2^floor(v/8) costs

    rho=2^floor(v/8) [4/(B mu^2)+exp(-L mu^2/8)].

For mu>=T^(-1/4096), L=2^floor(v/1024), this is at most
16 T^(-1/8+1/2048) + T^(1/8) exp(-T^(1/2048)/16).
For mu a positive constant and L=n^2 the analogous expression
is o(1) as well. This is a fixed-slot overflow bound, not a
claim that the union of clear branches is negligible.

## 5. Whole comparison and hooks

For each designated vote the test has **both** factor lists,
D',U',z' and the proposed literal plus setup. After the split
in Section 2, take the genuine group factors at their exact
positions. Generate all but one of the 2t vector pairs
independently and complete the last by their supplied XOR z_*.
This is the actual conditional distribution and uses only
private fields given to the comparison. Generate the other
groups and subbanks on the recovered block of *public matrix
columns* D_*. For this same vote use the other supplied D_j
at the other groups, independent group padding on them,
the common p and pi and the requisite setup. For the other
votes use the same initial packets and fresh vote randomness.
A peer in the distinguished group uses its regular first
list including the common first extras, not a newly generated
set of extras. The factor and vector aliasing, including other
votes in which the designation has already changed sides, is
then literal. No invocation of K has to see both inputs.

In the actual Sim the designated second list consists of
the other actual packets and the last extra. Its padding is
generated. Every other first list excludes the target packet.
U_* uses the supplied answer once; U0 uses extras only;
G_i uses that supplied answer, and A uses fresh padding only.
These suffice for every calibration, restoration, majority,
verification and correction. On designated overflow only
the dummy is used. No reconstruction of a private input is
required by Sim, including on an arbitrary supplied table.
Other clear branches have their own packets. In Real pay the
single designated clear-to-dummy change before the hybrids.
The Boolean bound is L beta+rho, eventually <1/(16C) at
beta<=1/(128 C L), C=2^100. There is no multiplier for t,
r_*, I/r_* or B. At a stopped term the full vertex inputs
are available for the independent nonneighbor completion;
a completed tree change still needs only the target tables
at its endpoints. No conditioning on a successful vote occurs.

## 6. Price

A and U' are common per group; D' is common over the enlarged
vote. U0 can be reused. The restoration uses at most 2k_b
global columns plus a constant number of group controls per
vote before polynomial overhead. pi is shared across the
enlarged vote and precomposed before the representative
restriction. The correction signs and selectors are row flags.
The triple-to-two reduction shrinks the excess over two by
at least the stated factor (check s=3,4,5 directly, then add
three). The two XORs and carry fit depth 20; the remaining
O(log L) positions for the final addition and comparison
fit the stated conservative depth 128 log2 L+O(1). The
four-copy AND rule following the fixed product tests gives
O(L^256) times the maximum leaf cost, already counting
duplicate appearances of votes. In the constant-mu variant
rounding L to a power of two costs a constant factor.

With the stated simultaneous option budgets the vote costs
are poly(n) M/T^(1/4) global and poly(n) T^(1/2) per group.
Repairs cost poly(n) M/T^(1/8). Since g_*/r_*=1/t<=T^(-3/4)
and r_*<=J eventually, the total is <=2^(h-v/8+o(n)).
The claimed xi=1/(32*65536) has slack. This audit leaves
the separate array and outer dependencies and conditional
eps=xi/[144(8+xi)] unchanged.

**Verdict.** Q161 reduces the full objective to a quantitatively
different literal issuer task. It does not certify such an
issuer. See [calibration](polarized-calibration.md) for what
is useful on the polarized route.
