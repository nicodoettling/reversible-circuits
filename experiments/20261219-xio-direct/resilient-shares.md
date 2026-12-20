# Q15. Constant local error together with vanishing disclosure

19 December 2026. **Author reduction; missing issuer.** Strengthens
[Q14](vanishing-cover.md) on correctness. Both the statistical
discrepancy and the probability of an incorrect *single field symbol*
of the honest weak issuer can tend to zero arbitrarily slowly. In
fact the latter may stay below a fixed constant (Section 6). The
former is still a whole-transcript requirement. Even these relaxed
requirements are not proved for a general construction. The result
does not change the required final accuracy or security rate.

## 1. Parameters and interface

Use the scalar input and five-state convention in Q14, with the
same inner d, m, k, u, Q, B, J, outer garbling array width M and
outer locality bound d1. The P of Q14 is now replaced by

    P = floor(m/2^20),     L = floor(P/2),
    t = floor(L/d1),       e = floor(P/8).

All three of P,t,e are Theta(n) eventually, including at the smallest
h in the public range. Use l=ceil(log2(P+1)) and K=GF(2^l), with
the same points and basis as Q14. Work above the deterministic cutoff
P>=16, L>t>=1; as d1>=7 the latter holds eventually. Fixed constants
and public size bounds determine the cutoff, not security gaps.

Each party's table now has a K symbol at every (i,j), i in [I],
j in [M], before unfolding to bits. Print a fixed whole-product
list for accessing the bits, with a padded bit index. Use a fixed
A5 test on each product to get the intended bit on valid inputs
and a definite bit otherwise ([Q7](weak-prediction.md) Section 4).
All lists must have bounded legal syntax. The weak interface uses
the same R, B0, C0 and S as (14.1) with negligible alpha,beta and
delta=o(1), uniform on fixed party descriptions. It only requires

    for every fixed input tuple and (i,j),
    Pr_R[an incorrect l-bit symbol at (i,j)] <= eta = o(1).        (15.1)

This is not a sum over all addresses. Distinct addresses of a list
may fail together. Separate issuers still use fresh independent
randomness given all the input descriptions. No correctness
condition is imposed in the intermediate comparison laws.

## 2. A masked polynomial code

Use the same F_j and independent degree-t polynomial shares of
(z_i,s_i) as Q14. Do **not** apply the binary projection or the
Lagrange weights to the individual outputs. Instead start with

    b_ij(X) = F_j(q_i(X)),           deg b_ij <= d1 t <= L.

It has binary constant term F_j(z_i,s_i), a bit of the actual
garbling. Generate a fresh independent u-bit mask seed for each
row i and each t-subset U of [P]. Give it to the parties **outside**
U and nobody inside. With the long fixed composition in Q14 expand
it to independent-looking bits for a table of M polynomials r_iUj
of degree at most L-t-1. Specifically read (L-t)l bits per j as
coefficients of the polynomial, including the constant. This
requires only M poly(n) bits per seed. The proof uses the full-array
generator comparison separately, not any independence claim
about its actual bits. Set

    h_U(X) = X product_{p in U} (X-a_p),
    b'_ij = b_ij + sum_U h_U r_iUj,        Y_ipj = b'_ij(a_p).    (15.2)

The masks vanish at zero. Their degree is at most L. Each party
can evaluate exactly the needed terms because its omitted seeds
have zero contribution at its point. Supplied copies of the same
seed are identical at all its recipients. These are private shares,
not public global setup. There are <2^P+1 seeds per row; the input
length per party is at most

    l (|z_i|+u) + 2^P u < k

eventually, by u=2^m, P<=m/2^20 and |z_i|=2^o(n). All such lists
can be generated within poly(N).

**Joint exposure.** For any fixed exposed t-subset U, replace only
the stream for U in each selected row by actual independent uniform
bits. Its seed is missing from every exposed description, and all
uses in the hidden outputs can be computed given the one challenge
stream. This costs at most B eps_u in one direction. For each
column, multiplication by h_U maps the possible r bijectively
onto the subspace of degree-at-most-L polynomials vanishing at
0 and the exposed points. Indeed divide successively by the
distinct linear factors. Thus, conditional on the other coins, the
resulting polynomial is uniform subject only to its constant term
and the exposed evaluations, independently for each j. The values
specified at these t+1 points are consistent and can be extended
by interpolation before adding a uniform multiple of h_U.

As in Q14, exposed input shares are independent of all constants.
Sample the exposed edge information once per subset with at least
one exposed recipient. The exposed evaluations are computable with
these descriptions alone. Discard the hidden polynomial shares.
Use the prescribed constant bit from the original garbling; its
coin generator can now be changed to uniform at cost B eps_u because
its seed is not needed. Q9's uniform garbling law is identical
between the two equivalent inputs. Reverse, for

    gamma <= 4 B eps_u.

For fewer exposed parties extend to any t-subset, then discard the
extra private descriptions, retaining every output. The proof does
not supply all private seeds to an observer. The generator test
size includes generating all other mask streams and distributing
the correct copies, a polynomial cost in N. Although there are
exponentially many subsets in P, only one stream per selected row
is changed for a fixed exposure test.

## 3. Correctness including failures

At every (i,j), choose a degree-at-most-L polynomial agreeing with
at least P-e of the party readings there, and use the coefficient
of the basis element 1 in its constant term as the bit. If none
exists use zero. Distinct polynomials of degree at most L agree
at at most L field points. As P-2e>L, at most one such polynomial
exists. If at most e readings are wrong, (15.2) is that polynomial
and the returned bit is exactly right. This includes errors in
different bit positions of one party symbol.

Condition on all party inputs. For each fixed (i,j) at least e+1
erroneous parties have probability at most 2^P eta^(e+1), by
independence of the weak issuers and a union bound over subsets.
Thus the honest probability of needing the direct fallback is at most

    Fbad = I M 2^P eta^(e+1) = 2^(-omega(n))                         (15.3)

for any uniform vanishing eta. This includes all rows and all
positions in the outer garbling, before decoding. There is no
independence assumption between columns, or on shared private inputs.
Use the full truth table and all five states to check the final
list and substitute the correct direct list if necessary. No such
truth-dependent test is used in the intermediate comparisons.

The same signed expansion as (14.4) gives the final gap bound for
q0 independent calls

    q0 [ 2 Fbad + J (2 P alpha + 2 D_t + A_t (2 P beta + gamma)) ],

where A_t<=3^P and D_t<=2^P (2 delta)^(t+1) eventually. Both
statistical charges are negligible in N since e+1 and t+1 grow
linearly in n. The number of computational comparisons paid in
the bound is polynomial in N. Condition on interparty inputs for
the signed tail, average over them before using exposure, as in
[the review of Q14](review-q9-q11/vanishing.md).

## 4. Fitting the actual lookup lengths

At a fixed outer column j and symbol bit, each term of (15.2)
uses a public subset-specific linear combination of O(poly(n))
field coefficient bits. Their locations are fixed at that column
and the individual local generators have constant locality. The
term therefore has fan-in-two Boolean depth O(log n). The base
polynomial has constant degree and evaluates on fixed field inputs
at the same depth. Charge **six** layers
per XOR, enough by forming (x AND NOT y) and (y AND NOT x), then
an OR via De Morgan. Balanced summation over at most 2^P+1 terms
costs depth

    H <= 6P + O(log n).

Unfold and pad each party bit at each column to a full tree of
depth H with public gate truth tables and fixed private leaf
indices. As in Q9 impose the same shape and decoder, not a lookup
of a u-bit string inside the formula. Its inner encoding needs at
most O(4^H) bits and coins, by the label recurrence and the number
of nodes. With a padded symbol index and an inner offset this gives

    M' <= M 2^(12P+O(log n)) <= 2^(2b)

eventually. The inner local generator from Q9 fits this width
and retains the original locality. Use Q9 and Q12 at this width
as in Q14. The log price of the line arm relative to IM is at most
12P-m/2+O(log n); the rank arm saves at least
b-512dm-12P-O(log n) bits since IM/(I+M') is at least
2^(b-12P-O(log n)). The per-row override arm costs no more than
the line arm up to a polynomial. These bounds already count
the full printed lookup addresses per occurrence.

For clarity a coordinate of the next active label selects one of
four records and two payload halves using the two active indices,
then XORs three bits. Each selection by AND/NOT truth cases and
both XORs fit within 64 layers. The decoder above the line lists
thus has depth at most 64H+O(1), incurring whole-product expansion
at most 2^(768P+O(log n)). We can also charge all 2^(12P+O(log n))
inner offsets separately as a conservative extra factor. A fixed
group test to turn the accessed product into a valid bit is made
once at the interface, not at every Boolean gate.

To implement error correction for a bit, enumerate subsets of L+1
parties. Each subset defines one candidate by interpolation.
Its evaluations at all P points and at zero are fixed linear
functions of the selected symbols over the binary field in basis
coordinates. These use O(log n) depth. Compare all P evaluations
and count agreements by carry-save summation and prefix carries,
also of depth O(log n). For a candidate with enough agreement test
the desired output bit too, and OR the resulting bits over all
subsets. Duplicates are harmless by uniqueness. A balanced OR over
at most 2^P terms adds at most 3P+O(1) depth. The whole-product
cost is bounded by an additional factor 2^(6P+O(log n)), counting
all copies; charge an extra 2^P even if explicitly indexing subsets.
No efficient general error-correction theorem is required. This is
a reader for the nonsecret output code (15.2).

All party and bit multiplicities, final outer garbling offsets,
outer decoding and padding before the final scalar length cost a
further 2^o(n) factor. Thus a loose upper bound for the unpadded
scalar log length is

    log2(IM) - m/2 + 1024P + o(n) <= h - m/3 + o(n).

Here M=2^(b+o(n)); the displayed slack also covers the rank arm.
Take xi=1/(8192(d+1)) and final padding 2^floor((1-xi/2)h) as
in Q14. All uses of P and m are fixed public choices. The direct
fallback is 2^o(n); finite small parameters use the canonical table
convention. Time, memory, test sizes and every branch are bounded
polynomially in N. This is still a scalar result; use the separately
audited prerequisites before the outer conversion.

## 5. Remaining construction in the cover version

Use a separate Q12 instance per party, with the same independent
premises and telescopes of Q14 at the enlarged M'. Totalize the
output map **separately for each square**: a local failure produces
a fixed legal dummy row or square of readings, not a global failure.
For example, first normalize K as part of the compared law and use
the public image equations in Q12 on every branch. On inconsistency
choose zero coefficients and zero overrides throughout that square
and full common padding. Do not branch separately on any private list
cap or validity test, even without printing a flag. The selected
square comparison covers the complete party publication, including
these branches. The random tapes of other parties are fresh. See the
[internal review](review-q9-q11/resilient.md).

It suffices for Cover0 to fit its cap and satisfy (12.1) on an
honest square outside probability f0=o(1), uniformly over fixed
inputs. Then (15.1) holds with eta<=f0, since all coordinates of
one symbol are in that square. One can instead require only
correctness of the l-bit reading at each fixed (i,j) in the actual
weak publisher. There is no union loss over squares at the weak
stage. For Cover1 the Q14 requirement remains a simulator computable
from the actual garbled array under programming and the designated
context, with o(1) total variation at the specified joint scope.
The weak correctness is required only on the real endpoint.

Alternatively, if Cover1 is valid for the fresh Z lists under
programming except with probability f1, the common-map construction
gives (15.1) with eta<=f1+delta+alpha. Indeed the alternate readings
are correct on that event using the supplied alternate representations
and (12.1) for Z. The same test of one symbol against its fixed
correct value transfers back across the variation and the ordinary
computational change, with no witness in the latter. This argument
does not construct a pair meeting the variation condition.

## 6. Constant local error suffices

For the same layouts one may take any fixed eta0<1/8 in place
of o(1) on the right of (15.1). Do not apply (15.3) to all IM
addresses at this rate. Given all party inputs the error indicators
at a fixed (i,j) are independent with means <=eta0. For a small
fixed real v>0 the probability that more than e err is at most

    exp(P (eta0 (exp(v)-1) - v/8)) = exp(-c P)

for some c>0. Indeed use the product moment bound, 1+x<=exp(x)
and e+1>P/8. The derivative of the parenthesis at zero is negative.
Average over the inputs. A single fixed **scalar** address after
the outer decoder uses only 2^o(n) such symbols: it reads the
within-garbling offsets of its one input column. Thus it is wrong
with probability at most rho=2^o(n) exp(-c P)=2^(-Omega(n)).

Generate r=2n+1 independent entire packages with **no** verification
or source-dependent fallback inside. Take majority of the final
scalar bits of those packages by carry-save summation and comparison.
The garbling records themselves cannot be voted on across independent
encodings. By independence and a union bound the probability of
any wrong scalar address is at most

    Fmaj = 2^h 2^r rho^(n+1) = 2^(-Omega(n^2)).

Only now check the full product on every address and use the exact
direct fallback, with public padding. The final bound is

    q0 [ 2 Fmaj + r J (2 P alpha + 2 D_t + A_t (2 P beta + gamma)) ].

The majority is common postprocessing of the r unchecked packages,
so no conditioning on success enters privacy. Extra depth O(log n)
and polynomial multiplicity fit Section 4. In particular any
f0<=eta0 or f1+delta+alpha<=eta0 in Section 5 suffices.

More generally fix eta0<1/2 and choose rational numbers
eta0<tau<1/2 and 0<lambda<1-2 tau. Set e=floor(tau P),
L=floor(lambda P), t=floor(L/d1). The distance inequality
P-2e>L still holds. In the moment proof replace 1/8 by tau,
and in the signed tail retain t+1=Theta(n). All field operations
and subset enumerations have the same upper bounds. No growing
eta0 or vanishing margin from 1/2 is required or claimed.

**Gap.** A positive construction attaining the weak symbol accuracy
and vanishing *joint* variation remains open. The estimates do not
handle fixed positive privacy discrepancy, marginal-only privacy,
or a truth table of length comparable to the entire scalar input
domain printed as an output.
