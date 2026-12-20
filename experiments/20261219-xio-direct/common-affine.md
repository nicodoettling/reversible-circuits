# Q9. A common binary matrix and short lists of exceptions

19 December 2026. **Author reduction, conditional on a missing
algorithm.** This is a general shallow scalar reduction for comparison B
in [plan](plan.md). It replaces an arbitrary private Boolean formula at
the missing publication step by a **binary matrix product plus a sparse
list per row**, with one public matrix common to *all* rows. Neither
evaluation nor this matrix uses the private circuit topology. There is
no claim of a general private publisher here.

This is a different use of the pad in [Q8](sparse-transfer.md). We
first make the *original* row a linear expression with sparse exceptions.
The programmed pad can then use its own sparse list on the alternate
side. There is no need to have independent flips on the final scalar
outputs. In particular no correctness or security amplification of an
unspecified algorithm is assumed.

## 1. Concrete construction task

For I=2^a, M=2^c, a,c comparable and a+c=Theta(n), fix a public
matrix H of r rows and M columns over F2. For every i give the compiler
a binary vector u_i of length r and an increasing list L_i of at most
s distinct column indices. The desired bit is

    B(i,j) = u_i H[:,j] + 1[j in L_i].                               (9.1)

Every sum of bits here means XOR. The bit-program contract is the
rightmost-first whole-product contract of Q8: constants or choices of
two elements of A5 by one input bit, result the fixed 5-cycle on one
and identity on zero. The public dimensions, arities and bounds include
padding. The needed algorithm P must have poly(N) bounded cost, length
at most 2^((1-xi)(a+c)) for some constant xi>0, and negligible-in-N
failure probability eta for simultaneous correctness. It suffices to
ensure correctness on the honest inputs of Section 4. Every other
branch must have a bounded output, not necessarily be correct.

One sufficient comparison for P, **to be proved by construction**, is:
keep H and all other rows fixed, and replace one given (u,L) by another
given (u',L') satisfying

    (u+u') H = 1_L + 1_L'.                                           (9.2)

The *entire* publication should have gap beta negligible in N, allowing
nonuniform poly(N) tests including both input tuples. In particular
this is a proof target about generating descriptions given the two
witnesses in a comparison. It is not a request to recover any hidden
representation. Section 5 only uses one specific averaged version of
this comparison. A proof of that version would suffice. Neither
version is introduced as a security assumption.

The construction below needs only r<=2^(b/32), s<=3 M 2^(-m), where
b=ceil(h/2), n/4<=h<=n, a=h-b, c=b+o(n), and m is an explicit positive
constant times b up to rounding. These are simultaneous bounds with m
depending on a fixed locality. In particular there is room for the
matrix itself, every row vector and every exception list. No arithmetic
with long moduli, no products of unknown field entries, and no secret
choice of address map are needed in (9.1). The unrestricted requirement
is on *publication*, not on evaluating (9.1) given a representation.

## 2. Scope and independent premises

Write J=2^b. As in Q8 take a private fan-in two Boolean circuit on h
bits with a uniform public depth bound D=o(n). Use a common full binary
tree of depth O(D+log(n+2)), duplicating child computations, hardwiring
the four truth bits of each gate and selecting each input by a one-hot
mask of its index, with a constant option. The fixed gate selecting
a truth bit takes constant depth; an input selector uses one balanced
OR. Thus there are 2^o(n) private input bits, with a fixed topology
determined only by public bounds. Put all private bits, including the
row index, in z_i. Remaining external inputs are the public column bits.

Use these independent quantitative comparisons:

* Ordinary binary decisional LPN as in Q8 Section 1 with dimension
  k=2^(8m), noise probability k^(-1/2), on at most M samples, at
  the nonuniform size S below. Write eps_L for the gap. A comparison
  on fewer samples is obtained by truncation. We use no statement with
  auxiliary information about the LPN coins.
* An efficiently uniformly generated Boolean NC0 PRG with fixed
  polynomial stretch 1+tau>1, nonuniform polynomial-size security,
  as in [Jain, Lin and Sahai, Definition 3.3, PDF p. 14](
  https://opencryptology.org/2021/1334/versions/20240114T061328Z.pdf#page=14).
  Use just this independent Boolean generator premise, not that paper's
  FE, iO or group assumptions. If the seed length is w=2^floor(b/2),
  a fixed number of compositions gives at least 2^(2b) outputs for
  large b. Choose any fixed number l with (1+tau)^l>5. Truncate
  only at the end. Write eps_G for the sum of the l single-step gaps:
  replace an expansion of a uniform input by a uniform intermediate
  string and compute all later steps from it. The growing generator
  lengths lie between N^Omega(1) and N^O(1) uniformly over h. Each
  final bit has a public
  dependency list of constant size t0, by tracing the constant-depth
  gates back to the inputs through all l stages.

The two uses of LPN have separate matrices. All reductions use ordinary
bounded sampling with dyadic probabilities. Each assumption is on
the indicated nonuniform tests, with no passage from PPT uniformity.

## 3. A local private string with perfect decoding

For each j use an independent copy of the following public formula
encoding with the same z_i, at first with truly uniform coins. This
recalls the I10 construction in the prior experiment specified in
plan.md; its proof is included to delimit its use. A wire at distance
t from the root has a mask b_v and two strings S_v(0), S_v(1) of
length p_t=2^(t+1)-2. All are independent. If the actual bit is x_v,
its active label is

    (a_v, S_v(a_v)),       a_v=x_v+b_v.

Publish the leaf labels and b_root. For an internal wire v with truth
table T and children u,w publish four records, one per (a,b), equal to

    (y, S_v(y)) + S_u(a)[b] + S_w(b)[a],
    y=T(a+b_u,b+b_w)+b_v.

Brackets select halves of length 1+p_t, exactly by the recurrence for
p_t. Active inputs recover the active output label. Decode from the
leaves with O(1) bounded fan-in depth per level (coordinate operations
in parallel), then remove b_root. This is correct for **every** bit
string of coins. Every encoding bit is a function of at most seven
raw private or random bits, besides known column bits; for a payload
bit one needs at most three masks, two candidate payload bits and two
pads. The gate truth tables here are the fixed gates of the universal
formula, not extra private selectors.

With independent coins the full encoding is simulatable from the one
true output. Choose all masked bits and active strings independently
uniformly, and fix b_root from that output and its masked bit. Issue
the active records using these values. Every inactive record has at
least one inactive child string half; select one such half to mask
that record. No half masks two records. A selected half might earlier
have been an inactive payload, so integrate from the leaves upwards:
after replacing each lower inactive record by uniform it no longer
uses the half. The active records never use it. This proves independent
uniformity of all the remaining records and the claim. It works also
for constant gates, one-leaf trees and repeated logical inputs.

Pad each column to E=2^e bits, e=o(n), enough for both the record count
and the coin count, with unused record bits zero. Such a bound follows
by multiplying the number of wire occurrences by O(2^depth) per wire.
Use c=b+e and M=JE. Use the first M generator bits for the coin array
(one reserved block per column), and call the M-bit encoding G_i(x)
for seed x of length w. This is a deterministic calculation with the
private z_i held fixed. Each bit has a fixed dependency set of at most

    d = 7 max(1,t0)

entries of (z_i,x). Take the union over both candidates of any local
selection, as in the formulas above, not a path chosen by the values.
Dependence on j and the within-column index is public. Consequently
each bit has a multilinear representation over F2 of degree at most d,
obtained by its constant-size truth table. There is no assumption of
small fanout for a seed bit.

## 4. The common dictionary

Now set

    m=floor(b/(512(d+1))),     k=2^(8m),     p=2^(-m).

All further statements take m>=4 and sufficiently large h. Count
for each seed index v the number a_v of *encoding bit* dependency sets
containing v, using the public sets above. Thus sum a_v<=d M.
A heavy index has a_v > M k^(-1/4); there are fewer than d k^(1/4)
of them. Use independent uniform bits at these positions separately
in every row. At all other positions use one common uniform matrix
A with k columns, one row per nonheavy position. In row i choose

    s_i uniform k bits,    e_i iid bits of probability k^(-1/2),
    x_i[light]=A s_i + e_i,     x_i[heavy]=fresh bits.

Choices are independent across rows given A. Let x_i^0 use zero e_i,
retaining everything else. For each output coordinate expand the
polynomial of Section 3 on x_i^0. Its variables are the row's private
z_i, heavy seeds and s_i. Their number is at most 3k eventually,
since |z_i|=2^o(n) and k grows as a fixed positive power of N.
The public coefficients depend on A, the column position and the
public topology **only**. Use one fixed ordering of all squarefree
monomials through degree d, including the constant. With their values
as a row vector v_i and coefficients as columns of H0, we have

    v_i H0 = G_i(x_i^0),            rows(H0) <= (3k+1)^d.

These are explicit public columns and can be generated by distributing
products of at most d linear forms. Their entries need not be computed
by an online gate evaluator. In particular the row index is treated
as a variable, and no I-fold concatenation of dictionaries is needed.

Compute L_i as the support of G_i(x_i)+G_i(x_i^0). Its size is at most
sum_light a_v e_iv. Put B0=M k^(-1/4). For 0<=z<=1,
exp(z)-1 <= (exp(1)-1)z. Independence and 1+x<=exp(x) give

    E exp(sum_light a_v e_iv / B0)
      <= exp((exp(1)-1) d k^(-1/4)).

Thus the probability of exceeding M p is at most

    eta0 = exp((exp(1)-1) d k^(-1/4) - k^(1/8)).                    (9.3)

The estimate uses the actual public fanout. For example, a single
input on every encoding bit would not justify an iid output bound;
that input is heavy and has no perturbation in this calculation.

Append to H0 the transpose of a uniform binary M by k matrix W and
one independent uniform M-bit row V, to get H. Its height r is at
most (3k+1)^d+k+1<=2^(b/32) eventually. Honest vectors are
u_i=(v_i,0_k,0). The desired output (9.1) is exactly G_i(x_i).
A list cap s=ceil(2 M p) suffices. Totalize P on any oversized input
by a common padded dummy checked at its entrance. On honest tapes
the chance of requiring this is at most I eta0.

## 5. Only one kind of replacement is needed

Change the private description one row at a time between two equivalent
circuits. Retain the whole publication and the other rows in each
comparison. For a selected i:

1. Program the common pad by replacing V with
   G_i(x_i)+W theta+Z, where theta is uniform k bits and Z is independent
   M-bit noise of rate k^(-1/2). This costs eps_L. The reduction knows
   the complete ordinary row input, including x_i and L_i, before it
   receives the independent pad challenge. It never needs theta or Z.
2. Replace this row by u'_i=(0,theta,1), L'_i=support(Z). Its value
   is exactly G_i(x_i) by cancellation. The first list overflows with
   probability at most eta0. For the new list the same exponential
   moment with unit weights gives an upper bound
   eta1=exp((exp(1)-1) M k^(-1/2) - M p) for exceeding M p. Charge
   beta+eta0+eta1 including totalization. This is the **one missing
   algorithmic comparison**, only on these structured operands. In
   this comparison the proof has all choices and both representations.
   No LPN experiment gives the compiler secret data.
3. In the alternate experiment replace x_i by a uniform w-bit string.
   This costs eps_L on the light positions only. Given A and the
   corresponding challenge string, sample the heavy bits independently
   and compute G_i from the full supplied seed. Produce H0 from A.
   Sample W,theta,Z directly, set V by the programmed formula, and
   make every remaining ordinary row using A and its own independent
   coins. No field now uses s_i, e_i, x_i^0 or the former list L_i.
   In particular the overflow flag for the *old* list is not carried
   into this comparison. The new list cap can be enforced directly.
4. Replace the resulting local generator array by independent uniform
   bits at cost eps_G. Form G_i from the supplied coin string and the
   fixed z_i. By Section 3 this entire row encoding has identical law
   for the two descriptions, even with its dependencies in V and P.
   All other fields at this point either depend on G_i alone or are
   generated without the selected description. Reverse the changes on
   the second side.

If the stronger pointwise version of Section 1 is used, condition on
all the operands before the fresh coins of P in Step 2. With the weaker
averaged version require that one actual change with the stated law
and cap conventions, not a comparison given only the marginal of H.
Each primitive test size S includes both source descriptions, the
other independent calls, and all auxiliary computation and processing
of the affected publication, as in Q8. At most M samples suffice
also for A. Since b=Theta(n), k,w and N are polynomially bounded in
each other, with constants that can depend on the fixed locality.
In particular eps_G is for the full arrays in each composition, not
selected bits of the generator.

## 6. Decoder, sizes and verdict

A publication of (9.1) gives a list on a+c=h+e address bits.
Instantiate it at each of the E within-column constants and implement
the formula decoder on these products. Boolean AND and NOT use the
whole five-state rules of Q8. The extra depth is O(D+log(n+2))=o(n),
so even after unfolding the number of copies is 2^o(n). There is
only **one** P publication; copies, constants and inversions are public
postprocessing. Its resulting instruction count is at most
2^((1-xi)h+o(n)). Verify every address and every starting state
and use the direct private circuit on failure as in Q8. Eventually
pad to 2^floor((1-xi/2)h). For q0 fresh scalar outputs the gap is at most

    q0 [ 2(eta + I eta0)
         + 2 I (2 eps_L + eps_G + beta + eta0 + eta1) ].             (9.4)

This includes all changed rows even if the same source description
is used on every row. The displayed losses are negligible in N if
eta and beta are, under the two independent premises. Verification
and fallback ensure every-tape correctness. Use the common public
finite convention of Q8 for small sizes.

As a price check, given any one representation, there is an exact
**nonprivate** evaluator of length

    poly(n) (r(I+M) + I s).

For each coordinate of the product combine a row lookup and a column
lookup with one AND. To sum the r results, map true to one fixed
double transposition by the finite tests of Q7 Section 4, concatenate,
and convert back. Equivalently a suitable commutator with a constant
and products of conjugates implement the fixed conversions. Test
each exception slot in the same way, using a row lookup for each
offset bit and a live flag, and XOR the matches. Sorted distinct
lists ensure at most one match. A single bit lookup is a concatenation
over the true addresses of the corresponding balanced equality
programs. These facts give the stated cost, including copies. The
first term saves a constant fraction of b in the exponent and the
second saves m up to o(n). Construction time, coins, space, and the
cost of explicit matrices and verification are polynomial in N.
This check is not a privacy comparison for the literal instructions.

**Verdict.** Only Section 5 Step 2 needs a new privacy construction
at this scalar interface. It is enough to protect one ordinary versus
one programmed affine-plus-list representation, with a single common
binary matrix of subtable cost. There is no need for the auxiliary
publisher to implement arbitrary quadratic keys, low-depth circuits
as queries, independent products of high-dimensional field secrets,
or a noisy equality comparison. The obvious wide public algorithm of
Q8 comparing actual table entries still pays the whole table. The
nonprivate evaluator meets the length and correctness but is not
claimed to have this comparison. Obtaining both properties in one
algorithm, then auditing the composition with the older outer NCT
compiler, remains open.
