# A perfectly private issuer by translated table lookups

20 December 2026. **Keep, proved at internal restricted scope.**
[Q75 audit](open-checkpoint.md), [December B](../plan.md).
Rightmost first, N=2^n, original same-wire positive NCT conventions.
No cryptographic assumption is needed in this note. This is a
construction on supplied Boolean tables, not a claim about the
distribution of any cryptographic instance.

The public parameters below are fixed independently of the source.
The issuer reads the common bit table. It needs no list of active
variables, linear spaces, functions, or coefficients. It produces
identical **words**, not just equal products. Its usefulness is
proved for a restricted class. In particular:

* In the algebraic Q75 interface on M=2^m addresses, m=Theta(n),
  let the ordinary table be h=(X+Y)R+Z over F2 and the other
  description W+U with W=h+U. If each of X,Y,R,Z is an arbitrary
  function of at most (1-delta)m affine parities, for any fixed
  delta>0, the issuer is exact, with a fixed power saving in M.
  The four lists of parities can be unrelated. No restriction
  at all on U or W is needed. It even suffices for the four bits
  to have bounded degree on parallel flats of dimension delta m,
  separately in four different directions, with arbitrary changes
  of polynomial between flats.
* More generally one can take a signed threshold of products of
  such functions, with a small exponential allowance for total
  coefficient mass. There is also a weak-reading version.
* Via Q32, this gives an unconditional restricted comparison B
  theorem for entire permutations. For example arbitrary formulas
  with linearly many leaves that are **arbitrary affine parities**
  suffice for each bit in each direction, even with no common
  affine chart for the leaves. See Section 5.

The point beyond [the cylinder proof](cylinders.md) is that
enumerating all choices of large **linear** spaces would exceed
poly(N) time. We optimize translations independently in each
fiber. This makes the lookup address a nonlinear function of the
input, and paying for it literally is essential.

## 1. The shared translated lookup

All bit programs have identity or a common fixed 5-cycle on all
states, with constant or single-bit A5 instructions. We use
[the physical rules](../binary-route/array.md) Section 4:
depth O(log m) above input lists costs polynomially many copies;
long XOR costs a constant times the sum by converting once to
double transpositions and back. A lookup of a truth table on
t bits costs poly(m) 2^t, including testing the addresses.

For b in F2^t, z in F2^(l-t), l>=2t, and arbitrary known tables
D on l-t bits and U: F2^t -> F2^(l-t), the bit

    D(z + U(b))

has a deterministic literal program of length poly(l) 2^(l-t/16)
with 2^O(l) construction time. This is the unbalanced application
of [the XOR lookup](../binary-route/lookups.md) Section 2; its
stronger bound even gives l-t/4. Here is a short independent
proof sufficient for all constants below.

Separate the last t bits of z and U. For each of the 2^(l-2t)
possible first parts of z+U, test equality at cost poly(l) 2^t
and specialize D to a function B of the last t bits. Write w for
these last bits of z and v for the last bits of U(b). On w+v
of weight <=floor(2t/3), B equals its multilinear polynomial
truncated to degree floor(2t/3). Add a point correction for
each disagreement elsewhere. At most 2^(H2(1/3)t) corrections
are needed, by the binomial tail sum, H2 the binary entropy.
Each equality to a fixed w+v costs poly(l) 2^t.

In the truncated expansion every term has w-degree or v-degree
at most floor(t/3). Assign it to one such side, and combine all
terms with the same small monomial there. This yields at most
2 times 2^(H2(1/3)t) products of a w predicate and a v predicate,
each implementable at price poly(l) 2^t by tabulating in w and b
respectively. The XOR of these terms and corrections, gated by
the first-part test and summed over first parts, costs at most

    poly(l) 2^(l-2t + t + H2(1/3)t) <= poly(l) 2^(l-t/16).

Indeed H2(1/3)=log2(3)-2/3<15/16. All expansions take 2^O(l)
time. This accounts for U as a full table, not a unit-cost gate.

## 2. A vote from the table alone

Fix integers k>=1, t>=1 with (k+1)t<=m. Call a sign atom a
product of signs (-1)^f_i, with a nonnegative integer d_i per
factor and sum_i(d_i+1)<=k. Each f_i is a Boolean polynomial
of degree <=d_i on each coset of some linear subspace K_i of
dimension >=k t. Degrees are over F2 in coordinates on that
coset. Other coordinates may index completely unrelated
polynomials. Dimension and degree are invariant under affine
coordinate changes. In particular d_i=0 means an arbitrary
function on the quotient.

**Vote lemma.** Given only a rational table F: F2^m -> [-1,1],
there is a deterministic sign program G of length
poly_k(m) 2^(m-t/16), constructed in poly_k(2^m,bit size) work,
such that for **each** qualifying atom A

    E_x F(x) G(x) >= |E_x F(x) A(x)|^(2^k).                   (O1)

The vote G is one program, independent of which atom certifies a
lower bound. It is not required to be an atom.

Induct on the remaining budget k, keeping t. At k=0 return the
better constant. Always include this option. For k>=1 enumerate
all choices of t coordinate bits b with complement z, and all
anchor values c of b. For each b separately enumerate all shifts
u=(b+c,v) carrying that fiber onto the anchor fiber. Form

    F_(b,v)(z) = F(b,z) F(c,z+v).

Recursively construct G_(b,v) with budget k-1 on the m-t free
bits. Keep for each b the v_b maximizing the actual mean of
F_(b,v) G_(b,v). In the candidate output use

    G(b,z) = G_(b,v_b)(z) D(z+v_b).

For the analysis, taking D with values F(c,.) gives exactly the
average of those best means. To make D a sign table, separately
choose each entry's sign maximizing its contribution to the
linear form E F G. This can only improve that average. Return
the best actual candidate over projections and anchors, with
fixed ties throughout. The number of recursive calls per level
is 2^O(m), the depth k is fixed, and the rational products have
at most 2^k original factors. Summation and sign choices have
polynomial bit cost in the explicit table size.

To prove the guarantee take a nonempty witnessing product A.
There is a coordinate projection b surjective on K_1, by the
rank of a basis matrix. In this analysis only, draw c,b uniform
independently, and draw u=(b+c,v) uniformly in K_1 subject to
this projection. For x=(b,z) with z uniform, (x,u) is the
independent uniform law on the whole space and K_1. Thus

    E_(c,b,v) E_z F_(b,v)(z) A(b,z) A(c,z+v)
      = E_(coset of K_1) (E_(x in coset) F(x) A(x))^2
      >= |E F A|^2.                                          (O2)

At each fixed choice in this average, A(b,z) A(c,z+v) is a
qualifying product at the next level. For the first factor the
difference is within one K_1 coset, so Boolean degree drops by
one, disappearing if d_1=0. For every other factor the two
restrictions can be in different cosets; the difference still
has degree <=d_i on cosets of K_i intersect ker(b-projection).
Each dimension drops by at most t. Hence the budget decreases
by at least one and all required dimensions are >=(k-1)t.

By induction the inner best mean after trying every v is at
least the conditional average of the absolute inner quantities
in (O2) raised to 2^(k-1). Taking the best c, convexity and
(O2) prove (O1). There is no requirement that the selected
translations lie in K_1 or even fit one affine map.

For the price, the fiber-specific recursive programs cost at
most 2^t poly_k(m) 2^(m-t-t/16), gated by equality of b and
combined by XOR. The other factor is **one** translated lookup
of Section 1. Multiply signs by XOR of their bits. This closes
the length induction, including m=2t at the final split. Using
one full anchor table per b instead would give no saving.

## 3. From votes to an exact issuer

Take fixed k and t linear in m satisfying Section 2, and set

    L=2^m,     g=floor(t/2^(k+16)),     W0=2^g.

For large m let sigma be the target sign. Suppose a finite real
combination of qualifying atoms with total absolute mass <=W0
has signed margin >=1 except on <=L 2^(-4g) points. Alternatively
assume directly that for each probability p with p_x<=2^g/L
some qualifying atom has absolute p-correlation with sigma at
least 1/(2 W0). The first condition implies the second: exceptional
weight <=2^(-3g), so the signed mean is >=1-(1+W0)2^(-3g)>=1/2.
No witness or evaluation of a real number enters the algorithm.

Run the exact rational capped-vote procedure of [cylinders
Section 2](cylinders.md) with cap 2^g/L. Each round apply (O1)
to F(x)=L 2^(-g) p_x sigma(x). Its correlation with the witness
is >=2^(-2g-1) in absolute value. Thus the produced vote has
p-correlation at least

    nu = 2^(-3g 2^k),

since converting the uniform F average back multiplies by 2^g.
For clarity, choose an odd T in [64(m+1)/nu^2,64(m+1)/nu^2+2].
Start uniform, multiply p_x by 1-(nu/4) sigma(x) G(x), then
renormalize proportionally subject to the cap by saturating
the largest entries first. The capped-vote entropy bound gives
fewer than L 2^(-g) majority errors: otherwise use the uniform
distribution on that many errors as comparator. Its relative
entropy from the iterates decreases in total by at least
T nu^2/8, exceeding the initial log L. The denominator growth
is polynomial in L by the same common-denominator update.
Correct every disagreement by a point XOR, in sorted order.

The literal majority expansion above the votes costs at most
poly_k(m) T^128 copies by the carry-save and final addition
bound in [Q22](../threshold-layers.md), also used in cylinders
Section 5. Even charging another T for the list of votes gives

    poly_k(m) 2^(m-t/16 + 774 g 2^k) <= poly_k(m) 2^(m-g).

The point corrections fit the same last bound. This is a fixed
power saving, including all five-state instructions and labels.
All rounds, scans and verification are bounded poly_k(L).
The algorithm is total: on a missed correlation threshold,
excessive error count or failed verification return a fixed blank
in the issuer application. On the promised class these events
cannot occur. For the direct permutation application below a
failed scalar can instead use a literal full lookup.

## 4. Explicit publication at the Q75 interface

On the ordinary side compute the known table h=(X+Y)R+Z. On
the other side compute W+U. Both run the same deterministic
algorithm on their resulting table, with public bounds. Fix the
program length in advance by identity padding, blank included.
At each letter all address bits and constants may be packed
options, hence the factor O(m) does not affect the fixed saving.
No preprocessing from W is needed. **For every matched pair** the
words coincide, even outside the structural promise. In particular
the bank, all auxiliary description data, and all repeated emissions
have identical laws with both sources given.

For the four-table example take fixed integer e>=0 and rational
0<delta<=1, k=4(e+1), t=floor(delta m/(k+1)). Each sign of
an operand qualifies as one degree-e factor by the individual
coset condition in the introduction. Any Boolean postprocessing
of the four bits, in particular (75.1), has a sign expansion of
absolute mass <=4 in products of these factors: take the Walsh
expansion of its sign on four formal inputs and use Parseval
and Cauchy-Schwarz, then substitute. No independence of the
actual four bits or common subspace is needed. Thus this issuer
has gain one on **every** promised ordinary input, with
gamma=delta/((k+1)2^(k+17)) available eventually in the packed
budget. The same proof works with any fixed number of operands
at the corresponding k.

There is also a genuine weak-reading option. If an atom correlates
with sigma by at least alpha in absolute value on uniform
addresses, use just (O1) with F=sigma. Its gain is >=alpha^(2^k),
without a threshold expansion or corrections. On all other inputs
choose the better sign by full-table evaluation, ensuring nonnegative
gain. Thus even a fraction p0 of such ordinary tables suffices for
gain p0 alpha^(2^k). The option count here allows any fixed saving
strictly below t/(16m) in the limit. On both versions the marked
comparison is deterministic equality. This is a restricted algebraic
result on supplied tables. **No distributional coverage of Q75's
ordinary streams has been proved or assumed.** The unconditional
application next does not need such coverage.

## 5. Whole permutations, unconditionally on a larger class

Fix rational 0<lambda<1/4 and integer k>=1. In each direction
of an n-wire permutation P allow the n scalar coordinate signs
or any basis of output masks. Assume each is a signed sum of
products as in Section 2, sum_i(d_i+1)<=k **per product**, now
with the following global conditions:

* Each factor has degree <=d_i on each coset of some linear
  space of dimension >=(1/2+2 lambda)n. Equivalently one can
  index arbitrary degree-d_i polynomials by the values of at
  most (1/2-2 lambda)n affine parities. The spaces may vary
  between factors, terms, bits and directions.
* Require margin >=1 everywhere and total absolute mass <=2^g,
  with t=floor(lambda n/(k+1)), g=floor(t/2^(k+16)).

The signed sum need only give the stated margin, not exact values.
Take z=floor((1/2-lambda)n) live bits in each direction, even
just the first z. On any coset a witnessing space intersects the
live space in dimension >=lambda n-1>=k t eventually. Degree
does not increase under restriction, and (k+1)t<=z. Hence the
scalar construction gives exact lists on every such coset at
price poly_k(n) 2^(z-g). **Alternatively** it suffices to have
the Section 3 criterion locally in each coset, with no global
compatibility at all. In this alternative only k t directions
in the live space are needed, and the exceptional-set allowance
in Section 3 applies directly.

For an unspecified output basis try each mask on each coset and
select a basis greedily in nondecreasing verified length, breaking
ties publicly. On a qualifying coset all n witness masks enter
the span by the price bound, so no dearer member is needed.
Recombine by XOR. Summing programs plus counts over cosets costs
poly_k(n) 2^(n-g) in each direction. With

    eta=lambda/((k+1)2^(k+17))

this satisfies [Q32](../fixed-subcubes.md) (32.1), including
z<=(1/2-eta)n. Apply Q32 Sections 2-4 with their deterministic
P7 routing. Thus for arbitrary fixed polynomial source bound
s(n), time poly(N,s), the eventual length is 2^floor((1-eta/64)n)
positive NCT symbols, same wires, rightmost first. Use Q32's
verification, padding, finite small dimensions and fallback on
nonqualifying endpoints. On the class the entire words coincide
for equivalent sources at any lengths, even with both sources
given and any number of fresh calls. This application uses
only the deterministic routing component, no private premise.

**Dense affine leaves.** For example take lambda=1/16. Consider
any binary formula with <=C n leaves, each an arbitrary affine
parity of the n input bits. Count occurrences, not distinct
parities. Give each such leaf unit weight, constants and guessed
cut values weight zero. While total remaining weight exceeds
n/4, cut a minimal subtree of weight >n/8. It has weight <=n/4
eventually, and its output is replaced by a guess. There are
at most ceil(8C) cuts. For each guess transcript, each bit of
consistency and the final output depend on <=n/4 affine parities,
not necessarily related across tests. The product of consistency
indicators times the guessed-branch output sign, summed over
transcripts, is the true sign since exactly one is consistent.
Each indicator is half one plus half its sign. The mass is
<=2^ceil(8C), k=ceil(8C)+1 suffices with degree zero throughout,
and this fits the bound eventually. The leaves need not be
coordinates in any common basis. There is no bound here for an
arbitrary DAG with linearly many nonlinear gates and unbounded
sharing.

More generally a unique valid transcript among <=2^g possibilities
suffices if consistency and the signed output can be grouped into
k functions, each on at most (1/2-2 lambda)n affine measurements.
The functions within the pieces can perform unrestricted local
computation. The transcript expansion above applies verbatim;
none of those measurements or pieces is provided to the compiler.

**Scope checks.** If the first factor is constant along its
space, its derivative vanishes and it consumes exactly one
unit of budget. For positive degree, taking the difference on a
different coset of another factor costs no degree drop from that
factor. Coordinate projections with nonsurjective restriction
cause no problem: they are merely extra candidates. The final
subproblem uses the constant option, including when its mean
is zero. No test for membership in the structural class or
choice of a witnessing subspace is needed. The price and exactness
statements do not by themselves yield unrestricted comparison B.

## 6. An NCT application with arbitrary affine wiring

In either direction, record one bit p_i per Toffoli in chronological
order. Keeping the current wires as affine forms in x and the
earlier records gives, for fixed matrices,

    p_i = (a_i x + sum_(j<i) C_ij p_j + c_i)
          (b_i x + sum_(j<i) D_ij p_j + d_i).

The output of any requested wire is affine in x and the records.
This is the actual update by its Boolean product, so the record
system has a unique solution at each x. No charge is imposed for
the intervening NOTs and CNOTs apart from the source length bound.

For fixed k>=2 suppose the records partition into <=k-1 groups.
For a group S form two matrices over F2:

    A_S : rows a_i,b_i, i in S;
    E_S : rows C_i,D_i restricted to columns outside S, i in S,
          using zero at later positions.

It suffices in both orientations, with potentially different
groups, that

    rank A_S <= (1/2-2 lambda)n for every S,
    sum_S rank E_S <= g.

Indeed guess the rank E_S linear measurements of external records
in a row basis of E_S, for every S. Under those guesses a group
can evaluate its own records in time order independently of all
other groups, using just the raw linear measurements in A_S.
To check the guesses, do **not** make a separate test factor for
every sending and receiving pair. Here is the full accounting.

Write t0=sum rank E_S, y for the t0 guessed bits, and M p
for the vector of the indicated measurements. Given y, evaluate
each group locally obtaining p_S(x,y). The consistency indicator is

    2^(-t0) sum_(w in F2^t0) (-1)^(w.y)
                                product_S (-1)^(w.M[:,S] p_S(x,y)).

This follows by pairing opposite characters for any nonzero error.
Multiply by the desired output sign: its local record contributions
merge into the same group factors, and the final affine sign on x
is one extra factor. Sum over y. Exactly one y is consistent, by
the original chronological equations; interleaving the groups
causes no extra solutions. The absolute coefficient mass is at
most 2^t0, not 2^(2 t0). Section 5 now applies with degree zero.
No partition or sending matrix is an input to the table compiler.

This includes arbitrarily many polynomially bounded gates per
group and dense external incidence with low total rank. For a
simple family, let a fixed number of groups each use at most n/4
raw forms and receive only a fixed number of external parities
in each orientation. Reusing the same incoming parity at many
places does not increase that group's communication charge. The
condition is sufficient; it is not shown for general NCT words.
