# Hard-budget noisy any-witness exclusions

All statements use a finite alphabet of d distinct involutions, even m=2h,
length-2/3 same-product moves, gate-coordinate Hamming distance, and an
arbitrary clean word W. Noise selects a uniform t-subset of coordinates and
replaces every selected symbol independently uniformly. A replacement can
coincide with its original value. The original clean W need not be recovered.
For application W is sampled by the exact compact NCT generator in plan.md.

## 1. Optimal literal-palindrome repair (proved)

Write E(Y)=sum_{i=0}^{h-1}1[Y_i=Y_(m-1-i)]. The distance to the palindrome
set is exactly h-E(Y): an unequal pair requires at least one changed symbol,
and mirroring either half attains this bound. This is a linear-time zero-step
witness attack whenever E(Y)>=h-t.

Condition on W and the selected noise mask. At least s=ceil(t/2) mirror pairs
are touched. For every touched pair, at least one endpoint is a fresh uniform
symbol. Its equality indicator therefore has probability 1/d. Indicators on
different pairs are independent because they use disjoint fresh randomness.
Consequently, writing a=h-t, the success probability is at least

    Pr[Bin(ceil(t/2),1/d)>=a].

If a is fixed and t>=2a-1, require any a touched pairs to be equal: success is
at least d^-a. For NCT d=(n^3-n^2+2n)/2 this is inverse polynomial in n,
contradicting negligible any-witness success at every constant slack below
m/2. This bound holds for every rewrite count T. If a<=t/(4d), a Chernoff
bound also gives success >=1-exp(-t/(16d)). These statements strengthen the
previous deterministic t>=h exclusion; they do not reach the main t=m/16.

## 2. Optimal freely reducible repair (proved)

An involution word freely reduces to empty by adjacent aa cancellations iff
its positions admit a noncrossing perfect pairing with equal labels on every
pair. For necessity, record the pairs cancelled in a reduction. For
sufficiency, cancel an innermost pair and induct. Fixing a pairing, its
minimum Hamming repair cost is the number of unequal endpoint pairs.

For even intervals [i,j), define F(i,i)=0 and

    F(i,j)=min_{k=i+1,i+3,...,j-1}
        (1[Y_i!=Y_k] + F(i+1,k) + F(k+1,j)).

The pair containing i divides any noncrossing pairing into its inside and
its following interval, proving the recurrence and its converse. Computing
F and an attaining repair takes O(m^3) time and O(m^2) memory, independent of
the group semantics or n except the gate representations.

Every freely reducible length-2h word has an explicit local route of at most
h^2 updates to a literal palindrome. Find any adjacent aa in the unprocessed
suffix, slide it to the front of that suffix via (b,a,a)->(a,a,b), refresh it
to (g,g) for one fixed alphabet gate g, and continue on the residual suffix.
Removing any aa preserves free reducibility. At remaining length L the pair
uses at most L-2 slides and one refresh. Summing yields h(h-1)+h=h^2 steps;
the endpoint is g repeated 2h times. Thus if T>=h^2, F(0,m)<=t gives an
accepted nearby endpoint and a concrete bounded witness. No identity test,
full truth table, original faults, seed, or planted history is used.

The all-gate-equal endpoint is only a search certificate. No path congestion
or mixing claim follows from this route.

## 3. Birthday improvement near half corruption (proved)

Let q=ceil(sqrt(d)), b=floor(m/(12q)), and assume T>=h^2 and t>=m/3.
If a=h-t<=b/4, the preceding polynomial-time DP attack succeeds with
probability at least

    max(0, 1 - 2b exp(-q/4) - exp(-b/16)).

Partition the first 12qb slots into b even blocks of length 12q. Each block
has 6q slots of each relative parity. The number of selected slots in any
one of these parity classes is hypergeometric with mean >=2q. Its probability
of being below q is <=exp(-q/4). One elementary derivation uses the
without-replacement exponential-moment bound by the with-replacement moment
(the elementary symmetric mean is bounded by the arithmetic mean to the
same power), followed by the usual multiplicative lower-tail bound
Pr[X<=mu/2]<=exp(-mu/8). A union bound over the 2b parity classes shows that,
except with probability 2b exp(-q/4), each block has q marked slots of each
parity. This is a statement about the uniformly sampled mask only.

Condition on such a mask and on W. Select any q marked slots of each parity
in each block. Their fresh gates are independent uniform symbols. Let X count
the q^2 cross-parity equalities in one block. The equality indicators are
pairwise independent, including when two pairs share one endpoint. Hence

    E[X]=lambda=q^2/d>=1,
    E[X^2]<=lambda+lambda^2,
    Pr[X>0]>=E[X]^2/E[X^2]>=1/2.

The last step is Cauchy-Schwarz. These collision events are independent across
blocks. A block with a cross-parity equality admits a noncrossing perfect
pairing containing that equal pair: pair its even-size interior adjacently;
pair the exterior adjacently when both exterior sides are even, or use one
outer pair joining the two odd exterior sides and pair the remainder
adjacently. Such a pairing costs at most 6q-1 edits. A block without a useful
collision costs at most 6q; the even leftover suffix costs half its length.
If B blocks collide then F(0,m)<=h-B.

B stochastically dominates Bin(b,1/2); its probability of falling below b/4
is <=exp(-b/16). Thus a<=b/4 is sufficient, giving the displayed bound. No
assumption about the clean-word law or its mixing is used. At m=2n^2 and NCT
d=Theta(n^3), b=Theta(sqrt(n)); this excludes noise levels with a growing
Theta(sqrt(n)) slack below half, with asymptotically overwhelming success.
The conservative constants only give a nonvacuous finite bound for large n.

## 4. Endpoint-assisted correction diagnostic (proved identity equation)

For observed Y=(g_0,...,g_(m-1)), let P_i=g_0...g_(i-1). Replacing g_i by a_i
has transported error E_i=P_i a_i g_i P_i^-1. For several changes, ordered
by position,

    eval(Y_corrected) eval(Y)^-1 = product_i E_i.

This follows by inserting the original prefixes between successive changed
factors. Thus a repair to identity requires product_i E_i=eval(Y)^-1.
For <=2 changes a hash join over md one-site possibilities solves the
equation. For <=3 changes, enumerate ordered pairs and look up the required
third transported error; store positions to enforce the order. The code
enumerates up to sixteen distinct identity repairs, independently of W.

At t<=3 this uses O((md)^2 2^n) time and O(md 2^n) storage with full
permutation tables (the <=2 variant is smaller). The 2^n factor is explicit;
this benchmark is not a polynomial-in-n break of the growing t=n^2/8
schedule. Semantic identity alone is not an accepted answer. Each resulting
candidate is fed to the blind routing attack and only a fully replayed
<=T certificate counts as success. Several accepted endpoints differ from
the original W, illustrating why original-instance recovery is too strict.

## Exceptional cases and dependencies

m=0 gives the unique empty palindrome and t=0. At m=2, all equal pairs are
palindromes and one pair refresh suffices. Odd m is outside this source; no
NCT parity obstruction is asserted. For d=1 every word of even length is a
palindrome. These attacks use only involutions and the declared legal
length-2/3 moves. They import no all-transposition mixing bound, LPN
reduction, external-paper security assertion, or gate-function oracle.
