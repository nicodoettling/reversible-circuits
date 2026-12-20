# Q96. Hidden dictionary pairs and short cycles

20 December 2026. **Author proof of a restricted same-wire
construction and a separate conditional scalar transfer.**
[December B](plan.md), [reference rows](row-certificates.md).
The underlying graph is only a witness. In particular there is
no need to find even one vertex name or one edge endpoint.

## 1. Hidden rows

Use Q95's I by J table, I=2^floor(h/2), J=2^b, b=ceil(h/2),
h=Theta(n). Let G be any additive abelian group. Fix rational
0<gamma<1. Allow <=I^(1-gamma) exceptional rows. Suppose that
on the remaining rows a family of functions R_i is given by

    R_i(j) = B_{y_i}(j+v_i) - A_{x_i}(j+u_i) + g_i(j).          (96.1)

Here A_x,B_y are two lists of arbitrary functions from the
b-dimensional binary cube to G. There are V<=I^(1-gamma)
names **in total** across the two lists. A common dictionary
can be used twice, counting its two copies. The x_i,y_i and
column shifts u_i,v_i are arbitrary, subject only to the
following agreement condition. There are shifts s_x,r_y at
the names so that

    v_i+u_i+s_{x_i}+r_{y_i} belongs to H,                       (96.2)

where H is some **set** of cardinality <=I^(gamma/4).
The + in the addresses means XOR. None of these quantities need
be supplied. In particular common per-row shifts u_i=v_i are
unrestricted (take all s_x,r_y zero). So are two different
shifts obtained by adding fixed per-vertex translations to
arbitrary per-row shifts, then perturbing one end within H.

Use a bipartite multigraph with edge i from left name x_i
to right name y_i. Color it by (96.2). Within a single color
c use vertex shifts s'_x=s_x at left and s'_y=r_y+c at
right. Then u_i+s'_{x_i}=v_i+s'_{y_i} on every edge of this
color. Parallel edges of one color give two-edge cycles;
there are no loops even if both dictionaries are the same.

For any single-color cycle choose a traversal and signs c_i=+1
for traversal along the edge and -1 for the reverse. Use for
edge i the column shift t_i=u_i+s'_{x_i}=v_i+s'_{y_i}, with
s' the adjusted shifts. Then the following identity holds
on every column simultaneously:

    sum_{i in cycle} c_i R_i(j+t_i)
      = sum_{i in cycle} c_i g_i(j+t_i).                        (96.3)

Indeed the two occurrences of every visited dictionary term
are at exactly j+s' at that vertex, with opposite signs.
This is an equation in G, not just a rank bound.

### How many rows can escape all short cycles?

Let l=ceil(4/gamma), d=2l. A graph on V>=1 vertices with no
cycle of length <=2l has at most V(1+V^(1/l)) edges. To see it
let m be its edge count and repeatedly delete a vertex of
degree <m/V, using this **fixed original** threshold. Deleting
all vertices would remove fewer than m edges. In the remaining
nonempty subgraph of minimum degree D>=m/V, a breadth-first
tree to depth l has at least (D-1)^l vertices if D>=2: two
different nonbacktracking paths of length <=l reaching the
same vertex give a cycle of length <=2l, as would a repeated
vertex on one such path. The smaller degrees are immediate.
The graph is simple because loops and parallel edges were
excluded by the same hypothesis. Empty graphs cost nothing.

Consequently any set containing no aligned equation (96.3) on
at most d rows has size <=

    I^(1-gamma) + |H| V(1+V^(1/l)) <= 3 I^(1-gamma/2).           (96.4)

Apply the preceding count separately to each color of the
good edges. For the exponent use 1/l<=gamma/4. The shifts
in this argument need not agree between colors.

## 2. First use: actual bit programs, without any assumptions

Use G=F2 and R_i=f_i, the known table. Suppose each good g_i
is a sum of at most k0 Boolean functions, k0 fixed, each of
which is constant on cosets of some linear subspace of
dimension >=delta b, 0<delta<=1 fixed. Spaces can be different
at every row and every summand. Global linear degree, the
number of distinct row spaces, and all values in the dictionaries
are unrestricted. Zero g_i can use one zero summand.

The following exact subroutine is the unit-correlation case
of [the translation argument](review-q9-q11/open-audit.md)
Sections 1-2, with a direct proof. Take k=d k0 (k0>=1) and
t=floor(delta b/(k+1)). Given only a table F on b bits which
is the XOR of <=k such summands, produce a whole five-state
program of length poly_k(n) 2^(b-t/16). This holds also for
translated summands. Outside the promise return a verified
program in the budget or blank.

Induct with p summands on m=b-(k-p)t remaining bits. The
required invariance dimension there is >=p t. For p=0 a
constant is enough. Otherwise enumerate t coordinate positions
x and write the other bits as z. For each x value seek a v_x
so the table on m-t bits

    F(x,z)+F(0,z+v_x)

has a successful recursive program with p-1 summands. Try all
v_x for each x **separately**. At a witnessing split a basis
matrix for the first summand's invariance subspace has a
nonsingular t-row projection, so for every x there is an
(x,v_x) in that space. That summand cancels. In each other
summand both restrictions have the common period space given
by intersection with zero on the split coordinates, of
dimension >=(p-1)t. Their sum has it too. Hence every search
succeeds at this split. Fix the first successful split and
the first passing choice per x. Recursive answers can be used
only after verification, so unintended successes are harmless.

Use one gated recursive answer per x and add back **one**
shared lookup of F(0,z+v_x), of cost poly(n) 2^(m-t/16) by
Q95 Section 2 since m>=2t. This closes the length recurrence
at fixed k, including the long XOR copies. Time is 2^O_k(b):
each level has 2^O(b) choices and the recursion depth is a
constant. Use ordinary lookups for the finite t=0 range.

**Compiler.** At each new row in Q95, try all <=d-1 distinct
reference rows and all shifts of the <=d involved rows.
Use the subroutine on the actual shifted parity. There are
at most poly(N) attempts for fixed d. If adding a row would
complete an aligned short cycle within the reference rows,
(96.3) is the XOR of at most k translated summands. Hence
that row is not added. The final set has (96.4)'s bound
without any graph data, including with extra equations accepted.
By (95.4) the scalar program length is at most

    poly_{k,d}(n) I J [ 2^(-t/16) + I^(-gamma/32) ].

Thus any fixed rational

    0 < theta < min(delta/(32(k+1)), gamma/64)                     (96.5)

is an eventual exponent saving. There is no cost in the exponent
for the number of possible choices of hidden dictionaries. The
entire algorithm uses the common truth table only.

## 3. Complete reversible application, restricted to this class

Take the [Q93 Section 3](affine-residual.md) substitution:
z=floor(n/3), h=z and eta=theta/4 for theta from (96.5).
For every scalar bit on every coset of the first z live
coordinates of the permutation and its inverse, require the
Section 2 property. The split between row and column bits can
be chosen per bit and coset by enumerating the binomially
many coordinate splits and keeping the shortest successful
one, in fixed order. The graph, lists, relative shifts and
period spaces need not agree between any two applications.
As usual, only the actual length sum [Q32 (32.1)](
fixed-subcubes.md) is needed; isolated nonqualifying slices
can use a literal table if this still fits.

The compiler first computes the permutation P of the supplied
positive n-wire NOT/CNOT/Toffoli list of length <=s(n) in
the original coordinates, rightmost acts first. Enumerate
all inputs, invert the table, and perform just the described
deterministic searches. The n 2^(n-z) requested programs on a
side plus their lengths cost <=poly(n) 2^(n-theta z), within
(32.1) eventually. Hence [Q32 Sections 1-4](fixed-subcubes.md)
with the [end-sort review](review-q9-q11/cylinders.md) gives
a word on the same wires of public length 2^floor((1-eta/64)n),
padded by the cited positive identities. The verification,
bounded small-n convention and exact fallback are those of
Q32. All tests and enumerations are poly(N,s) for fixed
gamma,delta,k0 and the stated polynomial bound s. At
qualifying inputs the entire word is a function of P alone,
so even unequal spellings give identical words, with zero
gap at any fresh multiplicity. On price failure outside the
class, exact correctness can still be met but comparison
is not claimed.

**Why two entries matter.** For example give I rows all
ordered pairs from two lists of sqrt(I) names (I a square),
take common shifts zero, and let each row have its own
unrelated periodic correction. Take distinct unit vectors
for the 2 sqrt(I) dictionary rows when J permits. All I
unperturbed pair rows are then distinct. No argument based
on repeated individual row values is needed. The dictionary
terms can instead be entirely arbitrary; at I large the
bound on V holds e.g. for gamma=1/3. Neither this example
nor the theorem is meant as a separation from every other
compiler.

## 4. Separate encoded application and scope

Now let G=Z/p and let R_i be **the residual w_i** of Q95
Section 4, not the output table. Keep (96.1)-(96.2), but
replace the periodicity condition by the requirement that
g_i has entrywise lifts of magnitude <=B0=2^o(n). No size
bound on A_x,B_y or w_i itself is needed. Use B=d B0 in
(95.6), requiring p>4(B+d+2). Every aligned cycle now supplies
a successful equation by (96.3). The compiler tests all
constant-size subsets, shifts and signs on the **returned
bits** as in Q95, not by inspecting the representation of w.
Equivalence of the observable parity is enough even if a
noncycle happens to pass. Thus (96.4) gives the length bound
(95.5) with any rho<gamma/2. If the required graph structure
holds with probability at least an inverse polynomial in N
and the joint record comparison is proved, Q95 gives the
scalar publication at the stated costs, with no need for a
public dictionary or a separate tag for each entry.

For example, the numerical interface (1) of the
[independent Q89 review](review-q9-q11/two-column-shift.md)
can have E polynomial in n. In (4) there, a **sufficient**
further property would be that the nuisance functions
j -> z_i^T F_j have a form (96.1)-(96.2) with small
remaining lifts. One could then include the E error in B0.
This specifies a target for *joint construction*; replacing
the independent tags by edge differences without reproving
the comparison is not justified. In particular the single
entry programming equality z_i^T u=1[i=a] used in that note
does not follow from the graph condition. Conversely (96.4)
has not been shown on the actual distribution of Q89.
The direct Boolean application and this scalar reduction are
different statements. No general solution of December B is
claimed.
