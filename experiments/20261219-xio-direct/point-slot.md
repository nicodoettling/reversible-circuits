# Q10. A single optional point suffices

19 December 2026. **Author reduction; missing short single-slot algorithm.**
This constructs the entire joint row and column assembly for the specific
[Q9](common-affine.md) comparison, given a much narrower local algorithm.
In particular the remaining transition involves **one empty slot versus
one point**, not two competing lists. The algorithm receives only one
of the two inputs. The comparison is a proof obligation, not a new
assumption. The extra computational premise in the assembly is ordinary
decision LWE, not an implication involving auxiliary key releases.

## 1. Local algorithm sought

Keep n,N,a,b,I,c,M,d as in Q9, with constant d the locality bound.
Decrease the exponent there to

    m=floor(b/(2^20 (d+1))),     B=2^m,     k=B^8,     p=1/B.

Thus r <= (3k+1)^d + k + 1 <= 2^(b/32768) eventually. All Q9 estimates
continue to hold because m=Theta(n); sample and security polynomials can
have large fixed degrees. Use

    ell=n^4,   q=2^ell,   Delta=q/2,
    D=2^floor(m/16),    R=Z/qZ,    P=n^2.

A public input to one slot consists of a B by D matrix A and a B-vector
z over R. The private input is x in R^D, b0 in R, and either an empty
mark or one position t in [B]. The bit index of a coordinate and the
coefficient b0 are unrelated. Write e_t for the unit column at t and
e_empty=0. The desired local map, on the m-bit address l, is

    A[l,:] x + b0 z[l] + Delta e_mark[l]      in R.                   (10.1)

A local machine should output a collection of ell whole-product
five-state programs, one for each bit of a common approximate value
of (10.1). The programs can also use public row bits as specified in
Section 6. On arbitrary uniform independent A,z, the application needs
simultaneous correctness for its honest slot inputs, up to circular
error at most 2^(3 n^2) at each l, with failure eta_slot negligible
in N. It suffices to have correctness for each fixed input independent
of A,z. It is harmless to sample the input independently of A,z and
apply this bound conditionally. The total length per slot should be
at most B^(1-gamma) for **some fixed** 0<gamma<1, with poly(N)
generation and time caps on every branch.

Here is the only privacy change needed. In a proof, generate

    A uniform,    theta uniform in R^D,   e independent small error,
    z=A theta+Delta e_t+e,      v=(-theta,1) in R^(D+1).             (10.2)

The distribution of e is the one in Section 2. Compare the entire
slot output on the following two private inputs, at the same A,z:

    ((x,b0), empty)    and    ((x,b0) + sigma v, t),     sigma=+1 or -1. (10.3)

The comparison must hold for nonuniform poly(N) tests including A,z,
theta,e, both private inputs, and every printed instruction of the
ell programs. It suffices that the gap be beta_slot for uniform (x,b0)
independent of (10.2), averaged over that experiment and uniformly for
each t and sign. Indeed the changed slot in Section 4 has exactly
this law. This statement even allows revealing the relation witness to
the *test*; neither the ordinary slot algorithm nor the earlier decision
LWE change gets any witness. The two desired functions differ only by
sigma e, since Delta=-Delta. Reverse (10.3) to delete a mark. In a
reverse change the translated uniform scalar vector is uniform even
conditionally on theta,e. No security with respect to changes at two
positions, encrypted secret vectors issued to a client, or independent
representations of arbitrary programs is requested of a slot.

For [Q11](positive-slot.md) use the smaller D from Section 6 throughout.
Allow slot error J2=2^(6 n^2) instead of J0=2^(3 n^2), but keep the
F box at J0. The total error bound becomes r J0 + P J2 < q/4
eventually. Include the once-per-bucket preprocessing in (10.3) and
regenerate the other slots with that same preprocessing; only the
remaining coins are fresh per slot. See the [review](review-q9-q11/report.md)
for the composed finite bound.

## 2. Outside comparison and column load

For concreteness use ordinary decision LWE on (A,A theta+e) versus
(A,z) with z independent uniform, q and D as above. For the premise
take independent integer errors of mass proportional to
exp(-pi u^2 / D^2), reduced modulo q. Write eps_A for its gap on
nonuniform size S at B samples. All are polynomial-size tests in D,
though with large fixed powers. No security of this distribution from
another premise is asserted. For an efficient *proof* sampler we can
instead work with e having independent uniform signed box coordinates
of width H=2^(n^2). The LWE comparison to uniform then costs at most

    eps'_A = eps_A + 10 B exp(-pi n^4) + B D n^2/H.

To see this, add the box to the second vector in either challenge.
Uniform is unchanged. For one original Gaussian error the probability
of magnitude above D n^2 is at most 10 exp(-pi n^4): its normalizer
is at least D exp(-pi/4) from the central integers, and the two tails
are bounded by twice the integral starting at D n^2. Inside the bound
translate the independent box and telescope the B coordinates. The
comparison (10.3) is required only for this **box** version. The
reduction around the ordinary LWE sample uses no given error positions,
trapdoor or key. There is no Gaussian sampler in the real algorithm.

Partition the I rows into I/B consecutive buckets of B. For each column
j of the common Q9 matrix H0 augmented by W and V (call the resulting
matrix Hmat to avoid the box notation), let E_j be the binary column
of exception flags in one bucket. With overwhelming probability all
these vectors have weight at most P-2 on the all-ordinary tables,
also with a prescribed mix of equivalent source descriptions. Indeed
for a fixed j, in each row at most d light seed bits affect its record.
Conditional on the common matrix A of Q9, a flag has probability at most
d B^(-4), and the row coins are independent. Thus the probability
of any exception is bounded by

    eta_load = (I/B) M (d B^(-3))^(P-1)                               (10.4)

where "exception" in this display means a bucket with excessive load:
take the union bound on all (P-1)-subsets. No assertion of independence
between columns is needed. Changing one row can add at most one flag
per bucket and column, even on an alternate row with arbitrary contents.
The larger cap P gives room for one more toggle on an intermediate
comparison. This argument relies on the actual Q9 distribution. It
does not follow from the bound on list lengths by itself.

## 3. Complete candidate using slots

Write U for the B by r binary matrix of coefficient rows in a bucket
and lift every bit, including Hmat entries, as 0 or 1 to R. Set
Z=(A | z), with A,z independent uniform, separately in each bucket.
Choose uniform T of size (D+1) by r and F of size B by r with
independent signed box entries of width 2^(3 n^2). Emit as public data

    Y = Delta U + Z T + F.                                             (10.5)

For each column j form the **private** aggregate a_j=T Hmat[:,j].
Assign the marked positions in E_j injectively and uniformly to P
numbered slots, with all remaining slots empty. Give these slots
uniform vectors w_jl in R^(D+1) subject to sum_l w_jl=a_j. Choose
P-1 independently and determine the last by subtraction. Use independent
choices for each column conditional on T and inputs, including fresh
slot machine coins. Give out only each slot's *programs*, not w, the
individual marks, T, F or their tapes. The public data Z,Hmat may
be retained. Run on a fixed schedule, padding missing slots. A common
dummy handles overloads.

The reader computes Y[l,:] Hmat[:,j] and subtracts the sum of all P
slot values on l. On the good event the result is

    Delta (U[l,:] Hmat[:,j] + E_j[l]) + error,
    |error|_q <= (r+P) 2^(3 n^2) < q/4

eventually, using circular distance on R. The sign of Delta does not
matter. The nearest-center bit is exactly (9.1); this is why binary
coefficients suffice even though the arithmetic in (10.5) is not
binary. No extraction of a group exponent is involved. Each individual
w is uniform given A,z,T and the private inputs because P>=2. Thus
over L0=(I/B) M P slot calls the failure charge on honest data is at
most L0 eta_slot plus load and finite sampling charges.

## 4. Change of one whole row

Condition on the Q9 operands before the independent coins above. The
two representations change a single row t in one bucket. Let delta be
its new coefficient vector minus its old one as **integers**, not as
bits, so every coordinate is in {-1,0,1}. Let

    c_j = delta Hmat[:,j] in Z,    |c_j|<=r.

Equation (9.2) says exactly that the column's mark at t changes by
c_j modulo 2. Other addresses are unchanged. Assume both loads are
at most P-1; the preceding Q9 distribution allows the charge (10.4)
for this. Keep other buckets as independent context.

Program z according to (10.2), adding Delta e_t to the second component
of the box comparison of Section 2. This costs eps'_A. The reduction
needs z itself but not theta,e: (10.5), all aggregate scalars, marks
and programs are efficiently generated. In the next comparison one
can generate (10.2) from its internal data. Reindex

    U' = U + e_t delta,      T' = T - v delta,      F' = F + e delta.

This preserves Y exactly since Z v=Delta e_t+e. T' remains uniform.
Keep the translated F' for all the following column changes. No
probability of hitting a prescribed value was divided out. The
aggregates must now be changed by

    a'_j - a_j = -c_j v.

Do this independently, **one column at a time**, while keeping Y fixed
in the coupling. In a column take |c_j| unit steps of the same sign,
none if c_j=0. Each step adds +/- v to the aggregate and toggles the
single mark at t. The net mark is correct even for negative or even
c_j. For insertion choose a uniformly random empty slot and insert t;
for deletion remove it from its unique slot. Translate that slot vector
by the required +/- v; leave all other slots unchanged. Uniform placement
is preserved: restricting a uniform injection by deleting a specified
mark gives a uniform injection, and adjoining it at a uniform unused
index is the inverse conditional rule. Translation is a bijection of
the two affine spaces of vector shares at each fixed placement. Thus
the endpoint has exactly the required law, including independence
between columns given the aggregate data.

For precision about using (10.3), one can sample the common context
*from the changed slot outwards*. Choose the placement of all marks
other than t, then its slot uniformly among the unused slots. Take the
empty-side share from the challenge. Its law is uniform, independent
of T, of the placement and of (10.2). Choose P-2 other shares uniformly
and solve for the last other share using the empty-side aggregate.
This generates the same other shares for both calls, since a unit
translation of the challenged share accounts for the entire aggregate
change. The context includes all preceding and subsequent columns in
their specified modes, both spellings, and Y. It can be generated from
the listed auxiliary inputs to (10.3). The different steps are *not*
multiplied together as independent advantages. Their number is at most
M r, and no extra factor for placement choices occurs. Only now
refresh F' to a fresh box and recompute Y, at cost at most
B r 2^(-2 n^2) by translation, including every matrix entry. Undo the
programming at cost eps'_A. This proves the Q9 averaged one-row
comparison with bound, before the finite sampling charges,

    beta <= 2 eps'_A + B r 2^(-2 n^2) + M r beta_slot + eta_load.      (10.6)

For unbounded exceptional list inputs retain Q9's cap rule and charge
its eta0,eta1 separately in Q9 Section 5. In particular a load or cap
test must use the *current* representation at each endpoint. No old
representation needs to be generated after the alternate is reached.

## 5. Size, timing and what is missing

The raw dense matrices are used only by the compiler. Integer sums and
products modulo 2^ell with fan-in two carry-save triples and parallel
final carries have depth at most 64 log2(r+2)+O(log(n+2)) for the Y
arm: Hmat coefficients here are bits, so first mask the corresponding
Y summands. In detail the number of summands minus two decreases by
a factor at most 2/3 per carry-save layer, and a triple uses at most
16 AND/NOT layers. The final addition uses prefix carry generate and
propagate pairs with associative composition. Each Y or Hmat bit uses
an ordinary row or column lookup of arity a or c. The nearest-center
test and subtraction add O(log(n+2)) depth. Even the whole-product
expansion of the resulting arm therefore costs at most

    poly(n) (I+M) (r+2)^128.

For the other arm multiplex the slot lists by the **public** bucket
index and column, using an address conjunction and a controlled
product with each bit-program, concatenating the mutually exclusive
address matches. The only depth above each such leaf is O(log(n+2))
for the slot sum and final subtraction and comparison. In particular
the r-term aggregation does not copy these lists. Their contribution is

    poly(n) (I/B) M B^(1-gamma).

These give a strictly positive constant saving in log2(IM)=h+o(n)
for fixed gamma>0 (take gamma<1). An inverse, a constant-sized
conjugation or a fixed test of a program product has its actual
copies charged. All whole-word tests include all the instructions.
All coefficients, addresses, slot placements and full verifications
use poly(N) work for fixed constants. Uniform placement without
replacement can use consecutive uniform indices among remaining slots,
by reducing n^2+ceil(log2(P+1)) fresh fair bits at each step. This
changes the joint distribution by at most L0 2^(-n^2) per publication.
Work with ideal choices throughout the coupling, charging this once at
each real endpoint (or per endpoint of (10.6)). Other non-slot choices
are exact dyadic draws. Nonuniform size S includes all surrounding
computations as in Q9, polynomial also in D. Independent final calls
use a telescope as in Q9, with verification and direct fallback for all
tapes. For small n, including B=1 or P<2, use the public finite
convention of Q8 rather than (10.3).

**Boundary.** A wide slot can evaluate the entire vector of (10.1),
add an independent signed 2^(3 n^2)-width box at each position and
print all bit tables in a canonical order. This meets (10.3) at cost
at most B 2^(-2 n^2) by translation, even with theta,e retained.
Its length is B poly(n), not B^(1-gamma). Conversely the plain
formula with x,b0 and the position written out is not a private
publication, and a B-entry table of public constants repeated inside
every slot also misses the bound. A useful short implementation must
share public lookup data across slots or use a short representation
of the public matrix itself, with actual path costs checked. Section
6 below addresses that distinction. No claim is made for a sublinear
implementation of this local task yet.

## 6. Shared public row inputs

The slot may use the bits of A[l,:],z[l] as additional input variables.
Require only correctness on those consistent inputs. In each output-bit
list require a public schedule of which variable is read at each
instruction, the same across all columns, buckets, programs of that
bit and placements. The two selected permutations may vary freely
and may coincide. The comparison covers both permutation choices of
every instruction. This version allows a short local arithmetic
circuit above public coordinates; it does not demand compression of
an arbitrary random table into its own local description.

For each fixed slot number, output bit and instruction position,
look up the two permutations as functions of (bucket,j), at a cost
poly(n) (I/B) M. Look up the fixed public input bit as a function
of the **whole row index**, at a cost poly(n) I. Both are simultaneous
inputs to constant-size Boolean controls: e.g. for each possible
resulting element of A5 test the relevant choice and apply the
corresponding constant element, factored into a bounded number of
5-cycles. Only one such test succeeds. Concatenate in the original
instruction order. This replaces the multiplexing cost in Section 5 by

    poly(n) ((I/B) M + I) B^(1-gamma).

Since B <= M this has the same saving. One does **not** conditionally
invoke the full public lookup inside every separate address match.
The same rule applies to any fixed polynomial number of additional
public inputs prepared from Z alone with a common layout. It does
not apply to public bits computed from private slot data. For example
the nonprivate calculation of (10.1) using its literal inputs has
depth at most 64 log2(D+2)+O(log(n+2)), by carry-save addition of
D ell partial products and prefix carries. This loose depth coefficient
is too large at D=B^(1/16); one can instead take D=2^floor(m/1024)
**throughout** the construction and in its ordinary LWE premise,
so that even this basic circuit fits after the 4^depth expansion.
Constants occupy fixed instruction positions; the hidden input bit
strings can be treated as constant gates. This example is only a
layout and correctness check, not a proof of (10.3).
