# Q67: substitution and an uncoded alternative

20 December 2026. **Keep; no blocking gap found.** [Checkpoint](slices-checkpoint.md).
[Q67](../random-slices.md), [December B](../plan.md), N=2^n,
positive same-wire NCT, rightmost first. Only the known point tables,
public affine maps and supplied prediction programs are used here.
The general short predictor remains unconstructed.

## 1. Coded reader

**Q67:69-118.** Put s=log2 q. In [Q65](../packet-code.md),
log2 B=3 ceil(n^(1/4))+O(1), so

    s = r + 4 ceil(n^(1/4)) + log2 t + O(1) = O(n^(1/3)),
    (t+1)s = z + O(n^(11/12)).

Thus the code itself is enumerable in poly(N), while one normalized
line has only q^2=2^O(n^(1/3)) bit probes. The lower bound on q
still gives b0/q<=9 rho/1024; neither that estimate nor the
characteristic-two reconstruction uses polynomially bounded 1/rho.
Fix F,u,W and the requested x *before* sampling an anchor. The
canonical direction and Q tie choices must not depend on its nonzero
line parameter. See [the Q65 check](packet-audit.md).

Use the same digit order and padding in interpolation and address
formation. First-nonzero flags are prefix ANDs of zero tests.
Inverse at zero can be totalized arbitrarily with a separate abstain
flag. Single-element field functions and powers with prescribed
exponents take O(s) depth by tables, not a table on t field elements.
All the polynomially many (in q,n) terms of an expansion can be
formed in parallel with balanced products and sums. The two binary
linear solves have dimension poly(q,n), a constant number of rank
stages, and depth O(log^2(q n)) by [project Section 2](project.md).
In particular try *all* multiplicities in parallel, not B sequential
systems. Vote counting on ceil(128 n^2/rho) votes fits the same depth.

The depth claim concerns circuits **below and above** W, not W itself.
For a letter with branches g0,g1 and computed selector b use
g0 (g0^(-1) g1)^b. Decompose the difference as a constant product
of 5-cycles and conjugate copies of the whole-product selector for
each. Concatenate in W order. A fixed predicate of the resulting
permutation costs a constant number of copies and inverses as in
[Q47](../redundant-frames.md). Unfolding the upper Boolean tree,
then each lower selector, costs at most

    (|W|+1) 2^O(log^2(q n)) = (|W|+1) 2^O(n^(2/3))

including probe and anchor multiplicities. There is no 4^depth
charge on a Boolean evaluation tree for all of W.

**Optional deterministic anchors.** For a retained W enumerate all
q^t locations and their true anchors, computing the signed vote V_x(y)
for every x. With R draws still to choose and current signed totals
S_x, minimize by conditional expectation the potential

    sum_x 2^(-S_x) (E_y 2^(-V_x(y)))^R .

The initial value is <=2^z exp(-4n^2)<1. Fixing a common next y
with minimum updated potential cannot increase it. At R=0 every
total is positive. Exact denominators divide a common power of two
with O((1+ts) ceil(128 n^2/rho)) bits. Enumeration is poly(N) and
only the chosen anchors are printed. This removes decoding failure
entirely by common postprocessing. Negative correlation can be
normalized only with the corresponding retained-law comparison.

## 2. Uncoded block corollary

**Proved alternative implication.** Keep Q67's z,l,p,gamma,kappa.
Write the raw z-bit address as (b,v), d=floor(n/16) bits in v.
Ask for one program W on the **ordinary** z bits of the same price.
Do not give it the block b selected for scoring. Call b usable if
u(b,v)+W(b,v) over F2 agrees with some affine function of v except
at <=floor(2^(d/4)) places. Require

    Pr_(F,W,uniform independent b)[b usable] >= p.

Retain W if any block is usable; ask for Q67's comparison of that
masked publication. In fact comparison retaining W only when a
uniform marked block is usable suffices. For a test contrast its
value on W with its value on blank. On a marked hit divide the
contrast by the total number of usable blocks, computed from u,W;
otherwise give zero. Its expectation is the any-hit contrast divided
by 2^(z-d). This polynomial loss is harmless (use two binary tests
and dyadic rounding to n^2 bits). No conditioning on rare success.

Enumerate the affine functions on each block and use fixed ties.
Store the flags, affine corrections and sorted point exceptions by
block. Lookup by b and test exceptions by v. A padded scan over
blocks with disjoint live flags costs poly(n) 2^(z-3d/4); XOR its
answer with W and gate by usability. **W is used once up to constant
copies**, not once per block. This gives a membership program and
the true bit on members, exactly the two inputs to Q67's stitching.

For coverage let mu be the displayed probability. Define h(x,S)
as the probability the block through x is usable, conditioning on
x in the sampled flat and its z-direction in S. Without S, mark
a uniform block first: its image is a uniform affine d-flat, and
conditioning it to contain x gives precisely the law of the block
through x. Indeed among the 2^(z-d) blocks of an injection hitting
x, exactly one contains x. Thus the first incidence calculation
in Q67:138-149 applies with **d**, averaging over extensions of
the marked flat. For fixed x and whole z-direction U the conditional
mean over parameterizations of x+U and coins is a function of U
alone, unchanged by S containing U. The second-moment calculation
in Q67:153-165 therefore still uses **z**, giving

    E (h(x,S)-mu)^2 <= 2^(-d) + 4 2^(2z-l).

Deficiency probability is O(N^(-1/16+2 kappa))=o(N^(-1/32)).
The hit probability on nondeficient x is still >=2^(z-n) p/2.
Use Q67's trial count, selection, subset parities and conditional
extension sampler for F unchanged. The new scan term summed over
trials costs 2^(n-3d/4+kappa n+o(n)); 3/64-kappa>1/32, so the
same eta works. This is a rare *local* criterion; ordinary global
correlation alone does not supply the block guarantee.

**Weak evaluations suffice on those blocks.** For instance on >=p
of pairs (F,b) suppose some fixed affine correction gives per-v
expected correctness sign >=rho outside the allowed exceptions
over fresh proposal coins. Require the ordinary joint comparison
of (F,one raw proposal), without rejection. Take an odd number
>=8 n^2/rho^2 of independent proposals at the same F and use
majority *before* finding corrections. XOR by a fixed bit commutes
with odd majority, so the union bound on the block loses at most
2^d exp(-4n^2). Use p/2 in the coverage calculation. One-call
comparison composes by regenerating the other draws at the supplied
F; the 2^o(n) physical overhead preserves the price. All operations
also work deterministically given the table and a list of votes
with the stated empirical margin. No extra primitive is invoked.
