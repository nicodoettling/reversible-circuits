# Q231 transfer audit and checkpoint

Role 2 on 146675c with direct drafts.
[Q231](../owned-errors.md) Sections 1-6, [Q230](../uniform-headers.md),
[Q228 audit](selector-audit.md), [fixed panels](projected-lanes.md),
[Q160](../fair-tiles.md), [plan](../plan.md).
**Keep as a conditional transfer.** No blocking error found.
The argument needs the *whole group* comparison with supplied
sparse tapes on available packets. Neither the old private
single-message contract nor a projected-products-only comparison
grants these inputs.

B: n wires, positive distinct-wire NOT/CNOT/Toffoli, unordered
controls, rightmost gate first, every fixed polynomial source
bound. Bounded poly(N=2^n) generation, exact same-wire action
on every tape, one length Theta(N^(1-eps)), constant eps>0.
Negligible-in-N gap for the entire words and fields given both
equivalent spellings even at unequal lengths, nonuniform poly(N)
tests and poly(N) fresh calls. This check is at the signed base,
not a new certification of the higher transfers.

## 1. The two sides and their ordinary comparison

Use b=ceil(h/2) for n/4<=h<=n-3, I=2^floor(h/2), Jsize=2^b,
M=2^(b+o(n)), W=2^floor(b/64), m=M/W^2, T=2^floor(b/65536),
K=2^(1+2 floor(b/8)). Use rbank=T^3, g=T groups, l=T^2
actual slots per group, l-1 first extras and one last extra.
Eventually rbank divides I and T divides M. At
d=l Rbase<=T^3, k=T^12, p=k+2d, r=p+n^2<=T^13, w=W-r,
we have w>W/2 since W>=T^1024. The dyadic delta=T^(-6)
is k^(-1/2). In particular W and N are polynomially bounded
in k with fixed exponents. Do not confuse k with k_b=K/2,
r with rbank or w with the full tile width W.

Real has the two extra pools, every actual slot and no
designation. Actual Omit at i uses only the full table of i,
the other slots and both pools. On available lanes the
preprocessor knows the fresh e,f used to make the corresponding
panel entries. On the missing lanes it puts fair fills. No
seed, switch, suppressed raw column or fresh noise from i
is available to Omit. Even for a completely arbitrary supplied
table it can still form its projection and the exact complementary
records. A failed head rank can use fixed clear fields where
available and a dummy at the omitted slot.

Only on the genuine full-input comparison, replace each of the
Rbase missing left columns and Rbase missing right rows per
tile in Omit by its programmed counterpart. Use the independent
binary decision input of Q229 Section 3 on W samples at k above.
For the chosen lane take its matrix as G0 or transposed J0
and translate its response by the original unmasked lane;
all other installed entries on this base use fresh independent
draws. The proof generates these original lanes and their
answers, including inactive lanes, and the entire independent
outside context. The replaced lane is not an input for
which the invoked sparse issuer asks for coins. In particular
the rank gate and (231.3) take only the assembled panel.
There is no gap conditioned on a rank event or prescribed
base. The Boolean cost is <=2m Rbase eta at enlarged sizes,
with **no** Real change and no such charge to honest utility.

This use of the original tapes is at the local comparison.
For a stopped nonneighbor pair, separate bottom vertices have
independent enlarged inputs by (D1); copy each supplied Q160
port to the mate with the prescribed seed translation and
identical switches and raw factors. Group-local masks are
new independent coins, never copies of a port on the mate.
On a completed tree switch use actual Omit with fair fills;
the supplied target table is the only use of that target.
Recompute the affected groups from the common original D
at the vertex, retaining the two prescribed edge aliases
across vertices. A proof-only programmed Omit is not the
procedure invoked there.

## 2. Why all the original fields can be restored

On a fresh joint proof trial the two arrays of raw factors
of all 2l packets are independent uniform given switches,
seeds, masks, noises and base panels. In particular the
switches have not been folded into the translated arrays.
Equation (231.2) is a simultaneous translation bijection
conditional on these data. Hence the resulting panels are
independent fair and independent of X,Z,e,f,flags and seeds.
This is before conditioning on an answer or on the original
lists. The rank-failure mass is <=alpha=2m 2^(p-r) by the
nonzero-combination bound.

Given a good r by p head G_H, every tail has 2^(w(r-p))
solutions for P. A uniform tail followed by a uniform
solution gives any particular P with probability
2^(-wp-w(r-p))=2^(-wr). The affine sampler in (231.3)
is uniform by linearity, surjectivity and equal fiber sizes.
The transpose statement holds independently for Q. Thus
sampling fresh heads, defaulting on failure, then setting
the tails using the supplied P,Q gives the right joint law
on success without conditioning the smaller challenge.
Generating the full raw columns from these fresh panels,
X,Z and the *test's* sparse tapes gives exactly the original
tapes, even at i. These operations are not performed by
the sparse issuer.

For each tile and column pi(Y)=L Y R has the coordinate
section Z -> S Z T0. The independent fair draw D0 plus the
section applied to pi(D0)+Dbar gives exactly the uniform
affine lift since I+section pi projects onto ker pi. Form
**one D** from this group, then generate every other group
from its own fresh setup and that same D. The other projected
dictionaries are not iid given this D. Nor are they
independently lifted. This is a joint averaged comparison,
with the designation retained, not a comparison given a
fixed panel. If the rest of the renderer needs unprinted
coins of the reduced issuer, this transfer would not apply;
(231.4) and the stated fixed layout require none.

The restored answer can always use the known desired Y,
adding the first pool internally if the read is selected.
The residual matrices are [I;P] times the head rows of Y
and the head columns of S L Y times [I | Q]. Both are
fixed by Y and the panels even on the missing slot. For a
reduced error E0 the restored error is exactly S E0 T0,
with the same weight. Canonical verification including
the other slots is common processing. On a head failure
the two laws being compared **after** the ordinary changes
have the same failure mass. On Boolean tests pay it once.
This gives, before the one designated overflow convention,

    beta <= 1/(256 C) + 2m Rbase eta + alpha,
    q_over <= 1/(1024 C) + alpha,          C=2^100.

Eventually these fit 1/(128 C) and 1/(512 C) respectively.
Use dummy at the designation on both overflows first and
pay just the honest overflow to use the exact clear Real
branch. Thus the signed cost is <=5/(256 C) with exact
Real utility on every tape. There is no sum of these losses
over other rows or groups. This needs the whole-output
comparison in Section 1, including all visible companions.

## 3. Price and the reserve extension

A repeated group-specific P or Q axis bit is a row action
on a fixed (tile,x) or (tile,y) scan. The two panels and
complementary coefficients need O(r M/W) global alternatives
and no new long table per group. No group can precompute K
new full controls. In (231.5), after choosing head positions,
the dictionary bits are *old* common controls at a fixed
substituted address. Evaluate their K-parity before multiplying
by the two axis bits. The same expansion at j<=3 addresses
has <=(r+1)^(2j) patterns. Each has one K^j-term parity of
fixed products with issued coefficients, multiplied afterwards
by <=2j scan bits. This is precisely
poly(n)(r+1)^(2j)(K^j+M/W), provided the coefficients are
not themselves selected at arbitrary varying positions.
With T^40 copies the largest power overhead is bounded
by O(T^118), so T^118 M/W<=M/T eventually and
T^118 K^3<=2^(3b/4+118b/65536+3)=o(M/T).
The exact list of permitted occurrences matters: neither
a different full selector per term nor a free tile-dependent
K^j array follows from this price. A single current Ubar
can gate two fixed expansions of the raw control, not two
independent setups or calls. Pay for every named strip.

Thus the cited scans, reserve, fallback and padded corrections
fit poly(n) M/T global and poly(n) T per group, i.e. poly(n) T^2
per subbank, with the old bounded product depth and parity
compilation. The scalar price including empty choices is

    2^o(n)[(I+Jsize) M/T + (I/rbank)(rbank+Jsize) T^2]
        <= 2^(h-floor(b/65536)+o(n)).

The inherited conditional xi=1/(4*65536), eps=xi/[144(8+xi)]
and bounded small-size conventions are unchanged.

For Q231 Section 6 the reserve and basis change act on
**Dbar**. Use one fixed always-on lane in a packet occurring
oddly in a nonempty XOR. Each designated cell has two
independent nonempty parities with probabilities in
[delta,1/2], independently across tiles at fixed panels.
The Q230 deficiency bound with a=ceil((K+1)/w^2) is at most
2^(l+1) exp(-a/T^12), negligible even over n^2 blocks since
a>=K/W^2. The reserved and remaining sparse coins are
independent across tiles. Do the Q230 basis completion on
these inputs, then lift that one Dbar to D as above. The
whole-group alternative supplies the first extras and all
other actuals as well as the final extra, so neither the
active alternative header nor its R factors need i. The
test receives every tape, while Omit receives only available
ones. These are not private encoder calls with arbitrary
reuse of the other message's opening.

**First remaining step:** construct the joint sparse issuer.
No additional assumption is introduced or assessed. In
particular the preprojection sparsity estimate alone gives
neither agreement of corrections nor a sampler for them.
