# Q94. Local parity checks of phases, with a binary correction

20 December 2026. **Author proof of a restricted construction
and a sufficient arithmetic criterion.** [December B](plan.md),
[affine residual lemma](affine-residual.md), [Q29](shift-bit.md).
Unlike interpolation by a basis of evaluations, we perform **no
division on noisy values**. Arbitrary integer sums are taken on
small public blocks. Only after returning to bits do we invert
a linear map. We can pay for many unrelated errors in a low-rank
space instead of insisting on exact annihilation of a mask.

This note constructs an actual publication algorithm. It does
not show that the required price test passes for every input.
The arithmetic conditions in Section 3 are sufficient, not new
security hypotheses. The transfers only use forward computations
on the common truth table and the public record.

## 1. Algorithm

As in Q29 use N=2^n, n/4<=h<=n-3, I=2^floor(h/2), b=ceil(h/2),
J=2^b, ell=2 ceil(n^4/2), q=2^ell and Delta=q/2. f is the
common Boolean table indexed by i,j. It is available by full
enumeration during compilation, not at the output. We may have
a public record P with a comparison on equal tables, or simply
use deterministic public functions of the table. Include all
transcript fields in the comparison. Never give the output
program oracle access to f.

In fixed public order use k candidate numerical tables T^a_i(j)
in Z/q, 1<=a<=k. Each scalar bit is evaluated over a public
row lookup and a public column lookup by fan-in-two Boolean
operations of depth o(n), with fixed layout and 2^o(n) bits per
lookup. This includes Q29 Section 2's actual T=U, and permits
separately priced public transformations. More generally use
the actual program price in Section 2. Require bounded poly(N)
construction including every table. All decisions in this
algorithm after receiving P are functions of (P,f) alone.
In particular no issuer opening or private input representation
is needed.

Split j=(u,t), where t has m<=floor(b/512) bits, L=2^m. Per
u prescribe an L by L matrix H_u with entries -1,0,1, invertible
modulo two. It can be specified by public lookup. For each
table and each row form the residues

    Y^a_i(u,s) = sum_t H_u[s,t] T^a_i(u,t) mod q.

Choose a single shift z_a using just Y^a. For B a power of
two >=4 I J and <8 I J, use the first shift in the grid
{l Delta/B: 0<=l<B} whose distance after addition to each
Y^a entry from Delta Z is at least Delta/(4B). For large n
all shifts are integers. Each entry forbids at most one shift
since the forbidden arc has length half the spacing. Thus a
shift always exists, even on arbitrary intermediate records.

Use the leading bit of the standard residue and compute

    F_i(u,:) = (H_u mod 2) f_i(u,:)                       over F2,
    P^a_i(u,s) = top(Y^a_i(u,s)+z_a).                            (94.1)

Rows within a block on the right of H are treated as columns.
Apply Q93 to the rows F_i on **all J coordinates at once** with
the list of k candidates P^a_i. The algorithm returns one
affine combination per row and a binary rank factorization of the
remaining discrepancy. Undo H_u modulo two on the **column
factors** of that discrepancy and on the predicted functions:

    f_i(u,t) = XOR_a c_ia ((H_u mod 2)^(-1) P^a_i(u,:))_t
                      + sum_l p_l(i) q_l(u,t).                  (94.2)

The coefficients have odd sum since the combination was
affine. All tables for c,p,q are computed from the procedure,
not from any witness. This is an identity including on the
arbitrary records, independently of any accuracy of T. In
particular, applying the dense inverse does not multiply the
*rank* cost. If the estimated length is too high, reject the
record before printing. Include all coefficients as ordinary
instructions and check the whole product on every address and
all five states.

## 2. Size and comparison

Write R for the actual rank from the algorithm. A conservative
whole-program bound in Q29's model is

    (I+J) [ k 2^(128 m+o(n)) + R poly(n) ].                      (94.3)

Here is explicit accounting. For fixed s evaluate the sum
in (94.1) using L copies with fixed t. H_u[s,t] is a lookup
by u, with cost poly(n) J per bit. Compute the signed summands
modulo q and include z_a. Each three-to-two stage of a carry-save
tree uses at most 12 layers of AND/OR/NOT on each bit, by
parity and majority of three, dropping overflow. With M inputs
the count changes to M-floor(M/3); the excess over two shrinks
by at least a factor 2/3. At most 2m+O(1) stages are needed.
The final two-word addition and the initial sign handling use
O(log n) depth by parallel carries. A fan-in-two formula of
depth D above the actual scans costs at most O(4^D) times the
largest scan length by the five-state commutator rule; OR is
by complementing inputs and output, which reverses programs
and adds constants but makes no extra copies. Thus even a
bound of 48m+o(n) layers suffices with room. XOR the selected
s terms of the inverse using L copies and the inverse selector
bit looked up at (u,t) for each fixed s. Use a constant number
of copies per AND and long XOR as in Q93. Finally combine the
k answers with the coefficient scans. All residual factors
already include the inverse, so their price is as in (93.3).
Fixed addressing of original input bits and fixed padding are
used throughout. Everything takes bounded poly(N) generation
when the table construction does.

For example, if k<=J^(1/8) and R<=J^(1-gamma), fixed gamma>0,
(94.3) gives length <=2^((1-xi)h) eventually for any fixed
0<xi<min(5/16,gamma/2). Choose strict slack and a fixed public
length; constant identity instructions can fill the unused
positions. No promise on intermediate records is needed.

Suppose the full P comparison gap on equal f is at most beta
at every required enlarged nonuniform size. The marked
publication (blank if over budget) has gap at most beta by
postprocessing including the common f. If the chance of obtaining
a nonblank is at least p>=N^(-A) for a fixed known A, on **both**
inputs, take the first success among ceil(n^2 N^A) independent
trials. The marked transcript telescope costs at most
ceil(n^2 N^A) beta; no conditioning on success in a computational
comparison is needed. The probability of no success is at most
exp(-n^2). At exhaustion use the fixed-length direct shallow
formula program of the actual input as in Q29, adding at most
2 exp(-n^2) to comparison. The fallback is exact, just like
(94.2). For deterministic table-only applications use one
successful compilation. As in Q29 use full lookups below a
fixed initial cutoff. Fresh repetitions of the whole publication
telescope at their requested multiplicity.

## 3. A grid criterion at the endpoints

Here is a condition under which no choice or computation on
private quantities is needed. There can be a different index
a(i) in each row. For that one candidate suppose the honest
numerical table obeys

    T^a_i(j)=Delta f_i(j) + x_i W^a_j + e_ij mod q,    |e_ij|<=E,

where x_i is an r-bit row, W^a_j are r-columns and the errors
admit the indicated integer lifts. In Q29 take the bits of
alpha_i and all corresponding shifted powers of v_j, E=2^(2 n^2).
Nothing additional is printed. Let M=2^l divide q, l>=1. For
each a suppose the transformed columns, except a total of d0
positions in the union of exceptions, can be written

    sum_t H_u[s,t] W^a_(u,t)
      = w^a_c + (q/M) Z^a_(u,s) + D^a_(u,s) mod q,              (94.4)

with at most K different c for that candidate, arbitrary
integer Z, and each D entry of lift at most D0 in absolute
value. The column index determines c, not i. Require

    L E + r D0 < Delta/(4B).

One can take D0=0. In particular any number of distinct
columns in a single coset of the order-M grid are allowed.
No dictionary, coefficients, exceptional set, x_i or assignment
a(i) need be available to the compiler.

**Claim.** With C(r,M)=M sum_{d=0}^{min(r,M/2)} binom(r,d),
the rank actually produced is bounded by

    R <= k (d0 + k K C(r,M)).                                    (94.5)

To see this consider only the witnessing choices. In F_i+P^a_i
the bit contributed by Delta f cancels exactly, including for
negative coefficients. The common shift makes the rounding
invariant when removing both small terms at once. Writing
a0=floor(((x_i w^a_c+z_a) mod q)/(q/M)), the residual bit is

    top_M(a0+sum_h x_ih Z^a_(u,s),h)                              (94.6)

with top_M the high bit modulo M. This follows by integer
division into cells: a translation by an integer multiple of
q/M leaves the fractional part unchanged. Equality at a grid
edge uses the half-open cell. No manipulation of fractional
values of a private input is a step in the publisher.

For each fixed a,c and each possible a0 in [0,M), (94.6) is
a multilinear polynomial in the x bits of degree <=M/2 over F2.
Indeed reduce each Z entry modulo M, let z be the resulting
nonnegative sum with a0, and take the coefficient of X^(M/2)
in (1+X)^z over F2. It is the desired bit: powers with
exponent 2^e contribute 1+X^(2^e), and the sum of all lower
powers is less than M/2. Alternatively expand

    (1+X)^a0 product_h (1+x_ih ((1+X)^Z_h - 1)).

Every factor using x_ih consumes at least one degree in X.
Thus one row feature per monomial, gated by the chosen a and
the indicated a0 for that c, suffices, with a column feature
carrying the coefficient and membership in the cluster. This
is a rank **proof**, not a requirement to publish those
features. Summing over a,c and allowing arbitrary values in
d0 columns gives d0+k K C(r,M). Apply (93.2) with the k-1
differences of the k predictions. This proves (94.5).

For polynomial r and M=o(n/log(n+2)), C(r,M)=2^o(n).
An explicit regime allowing growing k,K is k<=J^(1/8),
d0<=J^(3/4), K<=J^(1/2), which yields R<=J^(7/8+o(1))
and allows xi=1/32. The arithmetic proof concerns the true
draws only; failure to fit the price is decided on the actual
rank and actual programs, not a purported certificate.

## 4. A concrete family and the distinction from a low-rank table

For example take m=floor(b/512) and take H to be first
differences inside each block (keep t=0). Supply columns

    W_(u,t) = B_u + sum_{v=1}^t w_{a(u,v)} + (q/M) Z_(u,t)

with wholly arbitrary B_u, a dictionary of <=J^(1/2) increments
and arbitrary grid terms. There can be J distinct columns.
The first position in each block is exceptional; there are
J/L such positions. Formula (94.5) with k=1 gives rank
<=J/L+J^(1/2+o(1)). The identity (94.2) works without being
told these increments. Its inverse here is just prefix XOR.
One can also take b variable bits per column, let H take
mixed differences in m of them, and allow each full-precision
summand of W to omit some of those m bits. In this example
use the transform on subsets

    H[S,T]=(-1)^(|S|-|T|) if T subset S, else 0.

A summand depending on E of the m variables contributes only
at S subset E, by pairing T's at a bit outside E. If there are
2^o(n) summands each missing at least a constant fraction of
m, their union contributes J 2^(-Omega(m)) exceptional
positions. Arbitrary grid terms may still involve every bit.
This uses no restriction at all on how f varies between
the columns. It restricts the available numerical publication
for f, not just the secret rank r.

**Caution for Q29.** The **fixed** public mask condition (94.4)
cannot by itself hold with high probability for the unchanged
Q29 publication at a saving covering *all* shallow inputs.
Here is a direct consistency check for k=1. In that case the
price proof gives a low-rank correction for f. But the
topological argument in Q29 (29.3) takes the raw record on
*either* fixed spelling to the **same**, spelling-independent
middle distribution, also for nonequivalent functions. The
test of the displayed rank bound computed from public T and
a fixed reference f is polynomial in N. If the bound o(I)
held with probability 1-o(1) for both the zero table and
the table of equality of i and the low row-width bits of j,
both events would then hold simultaneously with positive
probability on that same middle record. For any one such
record the predictions are identical and the sum of the two
corrections has rank I, since the binary block transform is
invertible. This contradicts rank subadditivity. Both functions
fit the same padded shallow shape. This argument uses only
the already required forward comparison and elementary rank.

## 5. Even a list has a price on a common middle law

Here is a more general statement that also deals with **rare**
success. It is an elementary dimension bound on lists of
Boolean tables. No lattice, group or encryption operations
occur in the argument.

Let a=floor(h/2) and 1<=k<=I^(1-epsilon), fixed 0<epsilon<1.
Fix any record, supplying arbitrary spaces V_i subset F2^J
of dimension <=k. Call a table f covered if for some space
W_f of dimension <=R the row f_i belongs to V_i+W_f for
every i. If the criterion used the transform H independent
of f, simply undo it in the spaces. This covers the actual
k-predictor rule, whose affine choices lie in the linear
span of all k predictions. If

    k R <= I/8,                                                 (94.7)

there is a family of 2^Omega(n^2) shallow tables of which
**fewer than 2k** can be covered at once, eventually.

To see this take t=floor(epsilon a/2), eventually positive.
Use permutation matrices from invertible binary a by a
matrices D: the ith row is the indicator of column D i
in the first I columns, with zeros elsewhere. This is a
logarithmic-depth predicate by balanced XORs and equality
comparisons. For any one D, the number of binary matrices
agreeing with D on some t-dimensional space is at most

    4 * 2^(t(a-t)) * 2^(a(a-t)) = 4 * 2^(a^2-t^2).

Indeed the number of t-spaces is at most the number of ordered
t-tuples divided by the number of bases of a t-space. The
latter is >=2^(t^2)/4 since the independent-column product
of (1-2^(-j)) is >=1/4 (split off j=1 and sum the remaining
losses). For a fixed space the image on its complement is
free. The same product gives at least 2^(a^2)/4 invertible
maps. Greedily taking a map and deleting all the agreeing
ones thus gives a family of at least 2^(t^2)/16 maps with
pairwise agreement on fewer than 2^t rows. This count is
only an existence proof. No generation or enumeration of
the family is part of the compiler; every individual member
has the same short public circuit layout.

Suppose s=2k of these tables are covered. Project to the first I
columns; let W be the sum of their projected W_f, dimension
<=s R. Choose I-dim(W) coordinate vectors forming a basis in
the quotient by W. In any fixed row the s target vectors
have quotient rank <=k by the common V_i. For each of the s
permutations, exactly I-dim(W) rows hit one of the chosen
coordinate vectors. A pair of permutations agrees on fewer
than 2^t rows. Summing
the row ranks by counting **distinct** chosen basis vectors
in each row now gives

    k I >= s (I-s R) - binom(s,2) 2^t.

By (94.7) the first term on the right is >=3 k I/2,
and the loss is o(k I) since k 2^t/I<=I^(-epsilon/2).
The argument would still work if the V_i were chosen together
by an arbitrary common procedure. No algorithm finding the
minimum in (93.1) is being presumed.

Consequently, if a proposed rule has a **single common middle
record distribution independent of f**, and its menu before
row choices is a function only of that record and common fresh
coins, it cannot have inverse-poly(N) uniform success for *all*
shallow inputs at (94.7). Indeed the event that the compiler
actually outputs coefficients and residual of the required
rank is efficiently checkable given the table f. Under the
same middle law the sum of these event probabilities over
the family is <2k. On the other hand, if each honest success
probability is >=N^(-A) and the change to that law has a
uniform negligible gap, each middle probability would be
>=N^(-A)/2 eventually. This is inconsistent with the family
size. There is no sum of negligible errors over a superpolynomial
family in this proof: first use a uniform bound separately
on each probability. The gap hypothesis used here is precisely
the existing raw-to-middle step of Q29 if applying this
observation there. No statement about any primitive's security
is being made.

This conclusion concerns a **specific split and common
spaces**. It does not cover a library constructed from f
itself, nor (94.7) at larger rank, nor a record with only
an equal-function comparison. It is not a lower bound for
general reversible compilation. The example k<=J^(1/8),
R<=J^(7/8+o(1)) in Section 3 is near the product threshold,
not automatically inside (94.7).

**Remaining goal.** The constructed compiler permits choices
depending on the common truth table and varying by row. A
more promising input than the unchanged Q29 raw fields is a
record comparable only for equal functions, or a deterministic
table-only library as in Q93.
We have not obtained the required saving for general scalar
inputs. In particular no above-grid promise is inferred from
ordinary decision LWE, and the algorithm does not apply the
numerical transform to Q89's encoded data.

## 6. Positive transfer: compile from the middle when possible

Here is a separate, useful distinction from (94.7). Suppose

1. Given the public shape there is a bounded poly(N) sampler
   for a middle law M common to equivalent inputs. More
   generally M can also be generated from the common truth
   table, computed in poly(N) time. For a direct application
   to complete words the truth table is the full permutation.
2. On input (f,P) the **same** bounded public algorithm produces
   a candidate or blank, with all private information needed for
   this step already in P. It can use independent new randomness.
   Check the entire candidate, including size, layout and exact
   action. Suppose with a genuine record success has probability
   >=p>=N^(-A) for a fixed known A uniformly.
3. The change to M has gap <=p/2 on this one Boolean success
   event, including supplied f. In particular an already proved
   uniform negligible gap at enlarged sizes suffices.

Then there is a sampler with statistical gap <=exp(-n^2)
for this output interface, with the same length budget and exact
action on all tapes, assuming the same bounded exact fallback.

**Proof.** Generate M directly at most ceil(2 n^2 N^A) times,
with fresh candidate coins, taking the first verified candidate.
Each attempt succeeds with probability >=p/2. For two equivalent
spellings couple every bit of every attempt, starting with the
same computed table and public shape. Every success, rejection,
printed field, tie and padding decision is then identical.
Only on joint exhaustion need the fallback differ, with the
stated probability. A union bound suffices for fresh calls. This
is a statistical **conclusion**, not necessarily an unconditional
proof of the success rate. There is no need to evaluate the gap
or to sample conditioned intermediate records.

For Q29 the middle sampler simply chooses the public matrices
as usual and chooses all replaced labels and inner ciphertexts
independently uniformly with the stated shapes. The success
event of (94.2) with (94.3) is available even there. Thus *any*
adequate probability proof for that form of raw-only
postprocessing immediately gives statistical scalar comparison.
This conclusion alone does not remove independent inputs of the
array or physical handoff. Section 5 excludes one way to get
the success proof. It does not impose a rank constraint on an
arbitrary algorithm from (f,P).

The Q92 proof uses a different offset simulation (92.4) for
each selected row and generates other programs from **their**
private coins. It does not exhibit a single such M sampler for
all rows. Likewise the encoded Q89 comparison preserves a
function-dependent part. Neither theorem permits joint sampling
of the full output by replacing just the raw fields with their
middle law. This is why the construction goal remains a
comparison for the entire publication, not just for public
matrices or a small part of the output.
