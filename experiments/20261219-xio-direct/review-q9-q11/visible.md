# Q44: rank audit and a larger omitted dimension

20 December 2026. **Keep; internal proof.** [Q44](../visible-rank.md)
Sections 1-3 and a change to the row lists. No new assumptions.
Under the same [December B](../plan.md) conventions and using
Q44's remaining routing and exact synthesis, the omission allowance
can be **floor(n/50)** with the same eventual printed length.

## 1. Audit of the stated proof

**No blocking issue in Sections 1-3.** All spans are of functions
on the same N records, including 1. Both end spaces have dimension
n+1; k is the dimension of D/X and of D/Y, whereas h counts new
dimensions beyond their **sum**, not gates, peak wire count, or
rank in just one frame. At a Toffoli the product of the controls
is the difference of the two target columns. Thus the cumulative
span grows by exactly k+h from either end. Reverse traversal sees
the same columns up to a common permutation of records. Starting
instead with D gives exactly h extra variables. Dependent-product
checks are essential off the true rows. Reverse square-free
substitution costs at most one degree per variable, giving h+2
for those checks. The affine spanning argument identifies the
proposed row uniquely from x,y. These arguments use the witness
only for existence, not an enumeration even if its length is large.

For p=a or u, the space generated from X by the first
min(p+r,k+h) independent products lacks at most k-p dimensions
of A when k>a. Intersecting with D therefore retains at least p
directions modulo X. The degree bound p+r+1 applies to those
directions, not all of D. The reverse argument exchanges X,Y.
The d-bit ambient cube has dimension dim W-1; 2^(d-m+1)
presupposes independence of the unchanged rows, supplied later.

In the selector proof take g in the surviving linear space: maximality
applies to g and f+g. Both K_g and K_(f+g) lie in the stated
mixed-difference kernel; their intersection is K_g intersect K_f.
This gives the claimed min(j,m'-j) and geometric sum. The original
constants give 4(.039+1/256)+.002=.173625, before additive rounding.
Taking y masks in a fixed complement removes only an affine function
of x. Thus the full rank t+u is on the **ambient D cube**, after
the slice z is specified in the coefficients, not a rank assertion
about variations on the true rows.

## 2. Charge the selector inside the common kernel

For any p<=k use the first min(p+r,k+h) products as above. Their
input parts give a common K of codimension <=2(p+r). At least p
independent y masks modulo X have globally constant differences
on K. For a mask g let C_g denote its full space of directions
with globally constant difference.

Run the Q44 tuple argument with 10000 shifts. There exists a tuple
in K retaining those p directions and such that **every** survivor
g satisfies

    codim_K(K intersect C_g) <= ceil(n/10000).

Indeed a uniform tuple in K retains any violator with probability
strictly below 2^(-n); there are at most 2^n masks in the complement.
This is a proof statement, not a requirement to find K.

For this tuple run the same halving algorithm. In each of the first
12 steps the chosen K_f(V) contains V intersect C_f. Hence the
current V intersect K loses at most ceil(n/10000) dimensions at
that step. The total selector cost so far is at most
2(p+r)+12 ceil(n/10000). The remaining cost is <=2n/2^12 by
halving from initial maximum at most n. With early stop allowed,
the final selector therefore satisfies, eventually,

    t_p <= 2(p+r) + .002 n.                                      (V)

Try all tuples, checking surviving dimension and the **final**
selector length, not the unobservable intersection with K.
All ties can be deterministic. The exponent is large but fixed.
The same proof with any fixed smaller positive slack works by
first increasing the number of halving steps charged, then the
tuple size. It also works in the reverse direction.

## 3. Use affine slices at the two ends too

Keep Q44's b,m and set

    r=floor(.020 n),   a=floor(.475 n),   u=floor(.144 n).

If k<=a just use X,D,Y and the degree r+2 test for D. Otherwise
use (V) with p=u for the middle as in Q44: t+u<=.474 n<a
eventually. Separately use (V) with p=a to define D_L as X plus
the a selected y masks. Use the reverse selection to define D_R.
Here t_L,t_R<=.992 n. There is **no** need to pay entropy at
degree a+r+1. The middle address argument still uses only the
dimensions n+1+a and the separating end spaces.

In D_L coordinates (x,G_L y) the true rows are the disjoint
union over z of affine graphs

    S_L x=z,     G_L y=c_z+L_z x.

Every x on a slice occurs and gives one row. Parametrize each by
n-t_L free bits. At any switch in D_L restrict the m-1 unchanged
address forms to this parametrization. Let L_z^* count subsets
of those forms whose linear parts sum to zero after restriction.
Each nonempty sum is uniform on the (n-t_L)-dimensional dual:
the draws come independently from X or D_L, and already X
surjects onto that dual. The fixed outside addresses occur in X,
not at such switches. Thus

    E L_z^* = 1 + (2^(m-1)-1) 2^(-(n-t_L)).

For each fixed common address, solving the restricted equations
gives a list with compatibility test, of formal length

    2^(b+1-t_L) L_z^* .

This is an integer by rank-nullity even for negative exponent.
The list appears once per slice, with affine candidates in the
common address bits. No membership predicate is left to compute.
The expected sum of lengths per switch is <=2^(b+1)+2^t_L.
Add this actual formal sum divided by that bound to Q44's
conditional-expectation potential for each such switch, and
likewise in D_R. Each subset condition is linear in the unfixed
coefficients, so the same exact computation applies. The total
potential remains O(n), hence each sum costs at most O(n) times
its bound. The original balance, collision and middle-list
bounds are preserved up to constants.

Finally r+2<=.0201 n eventually and H_2(.0201)<.143
(equivalently 10000^10000 < 2^1430 201^201 9799^9799).
The three exponents before the common 8200 b allowance are at
most .618 n for small k, .992 n at the extended ends, and
(1-.144+.143)n=.999 n in the large middle, up to rounding
and polynomial factors, charging the single b in the usual
lists inside that allowance. Since 8200/2^25<.000245, this
fits Q44's .99925 n bound. All actual records still appear
exactly once in their applicable lists. Use the same routing,
one exact sparse correction, verification and padding. No
approximation of the endpoint is required.
