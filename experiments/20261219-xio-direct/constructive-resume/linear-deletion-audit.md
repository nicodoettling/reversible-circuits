# Q234 independent audit and checkpoint

Role 2 on 146675c with direct drafts.
[Q234](../linear-deletion.md), [Q233](../flat-records.md),
[Q231 audit](owned-errors-audit.md), [Q228 audit](selector-audit.md),
[Q160](../fair-tiles.md), [plan](../plan.md).
**Keep as a conditional transfer.** No blocking defect found
through Section 5. The change to the smaller law takes place
only on Delete; in particular this is not two invocations of
a comparison for hidden packets. The comparison for the new
ballots is still open.

B uses every fixed polynomial positive source bound, NOT/CNOT/
Toffoli on distinct wires (unordered controls, rightmost gate
first), bounded poly(N=2^n) generation, exact same-wire action
on all tapes, one length Theta(N^(1-eps)), constant eps>0.
Compare the whole words with all retained fields given both
equivalent spellings even of unequal lengths for nonuniform
poly(N) tests and poly(N) fresh calls with negligible gap
in N. Nothing here reconstructs a source from its answers.

## 1. Packet and basis laws

Use b=ceil(h/2) for n/4<=h<=n-3, T=2^floor(b/65536),
I=2^floor(h/2), J=2^b, W=2^floor(b/64), m=M/W^2 on the
existing M=2^(b+o(n)) grid, K=2^(1+2 floor(b/8)).
The subbank size T^3 divides I eventually. There are T groups
of l=T^2 actual packets. Q234 needs neither extras nor a
reserve. Hence d=l Rbase (not 2l Rbase), k=T^12, p=k+d,
delta=T^(-6)=k^(-1/2), and p<=T^13<W eventually. The sampling
and nonuniform sizes in N are polynomially bounded in k with
fixed exponents. The original upper decision dimension K/2
is not changed.

Moving a diagonal switch from a left column to its paired
right row leaves that lane product identical. At a stopped
call, use the unmasked raw arrays and the actual switches
at every supplied occurrence. The fresh G,S,e translations
apply to **all** raw left columns including disabled ones.
The identity P H_j+e_j=A_j is immediate from the insertion
block in (234.2). It needs no rank assumption on G or on
the actual X_j or B_j. The quantity z_j is drawn once, not
resampled between tiles. On arbitrary Delete input the zero
record replaces all of X_i and z_i; the original supplied
Y_i, even if inconsistent, is still present. No data needed
to create the translated unavailable block are used there.

In the genuine experiment, replacing its fair fill costs
m Rbase eta Boolean gap by the independent binary decision
term of Q231 at k,W. Use the given matrix for G in its tile
and translate the response by the originally generated
missing left lane. The original Y_i is known on those proof
tapes. Other installed columns on the same G have fresh
secrets and noises, and all uninstalled columns use fresh
fair bits. Neither the basis nor any printed field requires
the unavailable secret or error. This argument works with
the fixed limit on the basis trials and with all of P,D and
the input packet tapes retained. It does not disclose S_i
or O to the original comparison test. The Section 1 test
with its additional H,e etc. is used **after** this change.

On success the first invertible of the capped trials is
uniform in GL(p,2); the probability of failure in any tile
is <=m(3/4)^(n^2) by the product bound in Q233/Q230. For
fixed S,e the translation from all raw left arrays to V
is bijective even conditional on G. Hence [G|V] remains iid
fair independent of S,e,O, the unmasked right arrays and
flags. Right multiplication by O^(-1) preserves this law at
each fixed O. In particular P is independent of the stack
O [S;I_d], which is a uniform independent-column frame
by transitivity at any fixed S. For a fair p by d matrix
the probability of a nonzero combination vanishing is at
most (2^d-1)2^(-p)<2^(-k). Thus using the Section 1 iid
matrices instead costs <=m 2^(-k) on each side including
the whole joint view, not once per lane. No conditioning
of a supplied ordinary pair on a good frame occurs.

On this final law form the entire raw left arrays as
P H_j+e_j also for i in the proof postprocessor, then use
the supplied unmasked right arrays, switches and seeds. This
is a forward construction. Keep D and the actual aliases.
Create all other groups with fresh private panels on the
one D. No alias needs a reused private mask from this group.
At stopped nonneighbor calls the disjoint incident inputs
admit the Q160 completion with the supplied tapes at their
mates. Completed tree calls use the actual unprogrammed
Delete with its target table only. The operation here does
not change their edge coupling or attach a target opening.
Keep the physical shift if averaging the designation.
There is no multiplier for the other groups or subbanks.

Write a=m(2^(-k)+(3/4)^(n^2)), C=2^100. Given Q234's
smaller goals, the pre-correction Boolean cost and the
honest overflow probability are respectively at most

    1/(256 C)+m Rbase eta+2a,      1/(1024 C)+a.

These meet 1/(128 C) and 1/(512 C) eventually at the
stated ordinary sizes. The dummy-first argument of Q228
then pays the latter only once, giving signed base
<=5/(256 C) and exact Real utility on every tape after the
clear fallback. Other clear fields are available in both
calls. The proof does not need a simulated utility guarantee
on an arbitrary target.

## 2. Simultaneous ballots

Use s=4n^2+1 distinct primes <=2n^4 eventually. In the
central binomial coefficient of order 2n^4 each exponent
counts 0 or 1 for each power of a prime by the floor
difference formula. Thus each prime contributes a factor
<=2n^4, and the lower bound 4^(n^4)/(2n^4+1) gives enough
primes, as in Q233. Trial division takes poly(n) time.
The total number of buckets including empties is O(n^6).
Two different labels share at most n buckets because
the product of the associated primes divides the nonzero
difference of size <l<=2^n.

For a fixed tile row, any n+1 specified left hits cost
delta^(n+1), even including all disabled positions. The
subset union bound over the d lanes and all mW rows gives
M T^(-3(n+1))=2^(-Omega(n^2)). No independence across
the y addresses of a row is needed. On the good event,
for target j and its bucket B the actual vote is

    Y_j + sum_(a in B minus j) e_a B_a.

The last terms at the current row can come from <=n
labels, each affecting <=n buckets through j. Changing
any n records, even to arbitrary vectors on knowing all
the tapes, adds at most n^2 more affected votes. Thus
<=2n^2 can disagree, strictly below half. This holds
simultaneously for all j and addresses. With a single
deletion at i the entire pre-added coefficient for j=i
is unchanged; for each j!=i the only changes are additions
of the very same w_i on its shared buckets. The U_B never
change. The calculation does not treat the additions as
independent over destinations, or require distinct resulting
vote bits. At w_i=0 the change is empty. The printer need
not decide which row, if any, was deleted.

## 3. Price and scope

Each slot's s pre-added records have length
s(K+m p W). Each fixed P bit and each opposite coefficient
bit costs an axis scan of length mW, using row actions for
group-specific data. The K-bit header parity uses the global
D, with no second dictionary. A padded bucket selection uses
the predetermined membership pattern. The O(n^6) controls
are per group, not per slot. The majority count uses O(log n)
depth by triple reduction and a final O(log n)-bit addition
and comparison. Its unfolding and the five-state overhead
multiply the prices by poly(n), with long parities below
this tree. Including clear fields and canonical corrections,
the bills are

    poly(n)(K+p M/W+M/T) <= poly(n) M/T global,
    poly(n) per group, <=poly(n) T^2 per subbank.

Consequently the inherited scalar bound is
2^o(n)[(I+J) M/T+(I/T^3)(T^3+J) T^2]
<=2^(h-floor(b/65536)+o(n)). The small finite prefixes,
conditional xi=1/(4*65536), eps=xi/[144(8+xi)] and the
remaining outer dependencies are unchanged. This check is
of the reduction, not a certification of the entire stack.
No cryptographic assumption about a ballot was made.

**First remaining step:** obtain a full-publication comparison
for a priced transformation on the actual inputs. The
invariance for j=i alone or even exact reads at every position
does not give such a comparison.
