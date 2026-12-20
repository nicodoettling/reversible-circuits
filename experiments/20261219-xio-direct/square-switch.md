# Q12. Switching a whole square, with a comparison on released data

19 December 2026. **Author reduction, conditional; no general private
cover yet.** Uses [Q9](common-affine.md) and the [binary line
construction](binary-route/report.md), with the corrections in
[the review](review-q9-q11/lines.md). This is an alternative to Q10 and
Q11. It changes what has to be protected. There is one public pad for
each *relative* row, reused across squares. There is no comparison
conditional on knowing the two competing lists. They are not supplied
separately. The correlated data in (12.3) still have to be retained.
See the [internal review](review-q9-q11/square.md).

## 1. Parameters and construction

Keep Q9's original m=floor(b/(512(d+1))), k=2^(8m), p=2^(-m),
noise rate alpha=k^(-1/2), and a,c,I,M as in Q9. Write A0 for the
common seed matrix there. Put

    t=floor(m/2), Q=2^t, B=Q^2, J=I/B, D=64, R=127.

Work above the finite cutoff where Q>=127, 2t<=a and Q9's estimates
hold. Interpret row i as (g,l) with g in [J], l in [B] a point of
the binary affine square in the line construction. As there, a
single square has R partitions into lines. All additions are XOR.

For each l sample W_l uniform M by k, V_l uniform length M, all
independent. Append the rows of W_l^T and V_l to H0, in public
order, **once** for the whole publication. Thus

    r <= (3k+1)^d + B(k+1) = O_d(k^d)

since d>=7 and B<=k. Only the k+1 rows at its own relative index
are needed by an alternate row; ordinary coefficient vectors have
zeroes in all new positions. The height power r^64 therefore still
has base-two logarithm at most 512dm+O_d(1). No independent copy
of H0 or of the pad is stored for each square.

Draw ordinary seeds and arrays G_i as in Q9, with original exception
lists E_i=supp(G_i+G_i^0). For each square use a short sorted set K_g
of erased columns. Require at most T=ceil(M 2^(-m/2)) entries. A
sufficient validity rule for the supplied lists L is

    K_g contains j whenever sum_l 1[j in L_l] >= D.                 (12.1)

This sum is integral. Erase those columns, apply the line publisher
in its erasure mode elsewhere and store actual G entries at the
erasures. No erasure choices for other squares are used when
publishing this square. Trivial and full kernels are both permitted.
All calls use bounded fresh tapes. There is no need to cover every
64-subset separately. For list cap s<=3 M 2^(-m), the exact set on
the right of (12.1) has size at most Bs/D. At our choice of t this
deterministic bound need not fit T; Section 3 gives the tail needed
for the actual laws. Unlike the independent-cover reduction, there
is no factor binom(B,64) in the length or comparison.

The required whole-product line cost is, with fixed parameters and
all constants and choices counted,

    poly_d(n) ((I+M) O_d(k^(64d)) + IM/Q + I(T+1)).

Use (6) of the line report: group by monomials of in-square line
bits first, so that no large-arity line lookup is multiplied by
the rank factor. This is the same strict saving as line Section 4,
e.g. xi=1/(8192(d+1)) before final Q9 offset decoding and padding.
All new public matrices have size within the first term. Work in the
compiler including full enumeration is poly(N) for fixed d.

## 2. A smaller comparison than a witness-rich intersection call

Fix g, its original private descriptions and the public dimensions.
Draw only its ordinary rows and the common A0. Let G denote the B by M
array of their actual encoded bits, without any linear approximation.
Independently draw W_l, theta_l uniform k-bit, and Z_l independent
length-M noise of rate alpha. In both sides of the comparison put

    V_l = G_l + W_l theta_l + Z_l.                                  (12.2)

The *complete* comparison asked for is between

    (A0,W,V,G, Cover0(g,A0,W,V,G, ordinary data))
    (A0,W,V,G, Cover1(g,A0,W,V,G, theta,Z)).                        (12.3)

The last component in each is only K, not the coins or list inputs.
Both calls are bounded and total and normalize to at most T distinct
indices in a common fixed format. Only Cover0 needs (12.1), and only
on honest **uniform** pads, without access to their programming.
Cover1 is a proof-only simulator of K. It need not cover any Z list.
It must run on any supplied G with its own pads, without ordinary
data or the selected spelling. Neither call needs a validity guarantee
on **programmed** pads. We need a construction and proof of negligible gap nu on the
given draws, uniformly in g and the descriptions, with nonuniform tests
as in Q9. This is **not** a new assumption. The two fixed original
descriptions can be retained; the selected square's random tapes,
neither set of coefficients, and neither set of primitive noise
positions are given to the test. The gap need not hold separately
for each realized G or other random public input.

Here is why this weaker comparison suffices. For fixed public inputs,
G determines the line parities and, together with K, every override
bit. On the nonerased columns, the publisher chooses a uniform
coefficient vector in a public affine space per row: its image under
the public feature table of line Section 2 must be that row of G
on the nonerased columns. There is a common polynomial-time output
map given only these public features, G and K. Use ordinary elimination
over F2 to choose a particular coefficient vector for this specified
output, then add an independent uniform vector in the homogeneous
space. If inconsistent use a common dummy. This is sampling the
publisher's **output coefficients**, not an algorithm for finding
the private representation. No primitive coins are inputs or outputs
of the map. Affine-space uniformity shows equality with the actual
publisher using its supplied expansion whenever (12.1) holds. One
could use the common map even on the real side. It is not necessary
to condition (12.3) on (12.1) or disclose that event to a test.

Use this common map as the actual publisher on all tapes, not just
as an analysis device. Even when (12.1) fails, consistency of the
retained images suffices for correct readings, since overrides on
erased positions are exact. No raw array G is printed. A direct
comparison after the map would also suffice if it included all
released fields and A0,W,V; dropping G *before* the map would not.

The surrounding reduction can regenerate all other square data given
A0,W,V and the fixed descriptions for their current sides. These
squares all use ordinary rows, not (12.2). Fresh coins for their
Cover0 calls and all line choices then reproduce the exact joint
law. In particular neither an ordinary nor an alternate operand
from the selected square is needed for the postprocessing. An
overload dummy based on its *private* lists would violate this
argument if carried through the middle. Instead use the common map
and total covers, charge validity failures at honest endpoints and
do not print flags.

## 3. Endpoint correctness and how much room the lists have

Let F(L) be the exact high-load set in (12.1). On a real ordinary
square conditional on A0, at any fixed column the events in distinct
rows are independent with probabilities at most d alpha. Each
programmed Z_l has probability alpha. Without conditioning on any
cap or on V, on either law we have

    E |F(L)| <= M binom(B,D) (d alpha)^D <= M (d 2^(-3m))^64.       (12.4)

This alone yields an exponentially small in n, not negligible in N,
bound on overflow. A stronger estimate is available. For ordinary
lists let B0=M k^(-1/4) as in Q9; one light seed coordinate affects
at most B0 output columns. Expose all unperturbed seeds, A0, and fixed
private descriptions. Let e_lv range over independent light noise
bits. Let C_j denote the set of light seed coordinates used by
position j, |C_j|<=d. The number of high-load columns is bounded
above by the sum of indicators

    X_j = 1[at least D rows l have some e_lv=1 with v in C_j].

Each independent e_lv is read by at most B0 events. The conditional
means of X_j are <=p0=(d 2^(-3m))^64. For the Z lists take C_j to be
just its own noise coordinate and keep the same upper bounds, since
B0>=1. Put b0=ceil(B0). For any nonnegative functions f_j of these
independent inputs with read count <=b0,

    E product_j f_j <= product_j (E f_j^b0)^(1/b0).

Indeed integrate out one independent input at a time, applying
Holder with b0 equal exponents to the incident functions padded by
ones. Replace each incident function by its conditional b0-norm.
The new functions depend only on their remaining inputs with the
same or smaller read counts. Iterating composes b0-powers with
b0-roots exactly. Apply this inequality to exp(X_j/b0). Using
1+x<=exp(x) and Markov gives

    Pr[sum X_j > T] <= exp(((exp(1)-1) M p0 - T)/b0)
                     <= exp(-2^(3m/2)/4)                           (12.5)

eventually, since b0<=2 M 2^(-2m) and M p0=o(T). Thus overflow of
the exact high-load set is negligible uniformly in N. The honest
law has enough space even without a union of local calls. This proves
only a length statement. Merely printing F(E) and F(Z) is not a
proof of (12.3). The tail does not control extra columns introduced
by an arbitrary Cover0 rule.

## 4. Composition and first missing step

On a selected square replace all B uniform pads by (12.2), one at a
time. This costs B eps_L at Q9's M-sample ordinary premise. The
reduction uses only G and the challenge vector for each changed pad,
and generates every Cover0 as usual. Apply (12.3) and the common
output map. On the second side replace the B ordinary light seeds by
uniform, at cost B eps_L, a telescope with the common A0. In each
comparison generate every other seed using its own current rule and
the supplied matrix. Compute G from the actual supplied seed values
and generate the pads (12.2) with fresh known theta,Z. Neither
Cover1 nor the public output map needs the former seed decompositions.
Replace the local generators by true uniform coin arrays at cost
B eps_G. At that endpoint, Q9's garbling simulation gives the same
joint G law for the two equivalent descriptions, even with all
other selected-square fields computed from it. Undo on the new side,
then move to the next square. No simultaneous programming for two
distinct squares takes place.

Let f0 be the probability per square that Cover0 on honest uniform
pads fails (12.1) or its size cap. Use a total fixed-format K even
on failure. With the common map always used, the comparison proof
has no alternate correctness charge. For q0 fresh scalar publications
the complete gap after Q9 decoding, full verification, direct fallback
and padding is at most

    q0 [ 2 J f0 + 2 J (2 B eps_L + B eps_G + nu) ].                (12.6)

Indeed only an honest endpoint can need the source-dependent fallback
in this argument; charge it first, then compare the unchecked maps.
Use a single fixed size bound including other squares, calls, the
two descriptions and all postprocessing, polynomial in N and in
the primitive dimensions. All scalar programs implement the whole
five-state product with the required public padding and every-tape
verification. Finite exceptions use Q9's table convention. A validity
failure of Cover1 need not be charged if the actual algorithm rather
than an idealized repaired one is compared in (12.3).

**Unresolved.** Exhibit the two small cover rules and prove (12.3),
with negligible f0 and nu, or another publication route. The
comparison can use the full square as one object and has no joint
side information about unreleased list operands. Even after this step
the downstream NCT composition would require verification. No change
to the independent assumptions, and no implication between security
experiments, is proposed.
