# A spelling-driven issuer by random affine restrictions

21 December 2026 on 146675c with direct drafts.
[Checkpoint](line-issuer-checkpoint.md), [plan](../plan.md),
[Q215](../xor-slice.md), [Q139](../sampled-cut.md),
[Q209](../anchor-checksum.md).

**Actual algorithm on every source; partial proof.** Unconditional
exactness, short words, bounded work, full support on a common
space of control assignments and detailed balance are proved.
I do not have a general comparison bound in polynomial time.
The common space is not the fixed-length uniform circuit fiber.
In particular none of the stationary-law statements below is
itself a comparison theorem for the issuer.

The starting point is the supplied spelling. The only hard
conditioning used in the algorithm is on values it **already
attains**, including after previous changes. It never has to
find an initial solution from the endpoint table. The construction
can be used directly on the original words, not only on a
private spelling of a random check.

## 1. Printed algorithm

Use n-wire positive NOT, CNOT and two-control Toffoli with
distinct wires, unordered controls, rightmost gate first.
N=2^n, any fixed polynomial bound s. Fix an integer C>=1
independently of n. Publicly allocate s successive rounds of
one optional occurrence of every elementary gate in a fixed
order. A bit enables each occurrence. A supplied word R is
embedded in execution order with at most one enabled bit
per round; leave unused rounds empty. Subsequent states need
not have that property. Every assignment costs at most
O(s n^3) literal letters.

Construct a binary equation system. Use one variable per
enable bit **shared by all records**. For every input x
keep the n bits after each occurrence, prescribing x at
entry and P(x) at exit. Keep the unmodified bits by
equalities and add the enabled increment to each target.
The increment is the enable bit for NOT, its product with
the current control for CNOT, and for Toffoli first multiply
the two current controls and then multiply by the enable.
Use explicit variables for all product results. Thus the
constraints are affine or

    w = l k                  over F_2,                         (L1)

where w,l,k are affine forms in the current coordinates.
All equation and variable counts are polynomial in N,s.
For each assignment of enable bits there is exactly one
possible forward execution including product values. It
solves the system iff the assignment realizes P. Fill the
initial state by running R, not by solving this system.

Apply the update of Sections 2-3 with budget B=C n,
repeated 16(n+1)^2 times with fresh coins, to this state.
Only the last enable bits are used to print the word.
Verify everywhere. Use [Q215 Section 5](../xor-slice.md)
padding and finite conventions, for example to eventual
length 2^floor(3n/4), or use the unpadded state as Z in
(215.6) at the much smaller polynomial price. Every
successful update is exact; on a failed finite draw keep
the initial valid state for that attempt. The public length
and finite bound can accommodate every state, not just R.

## 2. A linearizing partition that can meet any other witness

Use fixed ties for all public choices. Eliminate affine
equations. One can strengthen that step as follows. For
each (L1) project the current affine space to (w,l,k);
intersect the at most eight possible triples with (L1)
and impose the affine hull of the surviving triples back
on the variables. Iterate while the dimension falls.
If every possible triple now obeys (L1), delete that
constraint. No step loses any satisfying point. In
particular, when the two input linear parts are dependent,
their product is affine on binary points and this step
eliminates the constraint. Empty projections never occur
on the realized branch because we track a solution.

Split into independent systems when possible. A concrete
implementation takes as linear coordinates a maximal
independent sublist of the linear parts of all the remaining
forms, completed to a basis. For every product join all
coordinates occurring in its three forms. Take connected
components, including the free coordinates separately.
One can try further public changes of basis first, using
the one giving smallest largest component by product count.
The point set is an exact Cartesian product in these
coordinates. Resample all free bits fairly. All maps back
are fixed affine substitutions, not witness choices.

In a component with products, choose one of them by any
fixed public rule. Choose a uniform member of

    l, k, l+k.                                                (L2)

Restrict this form to its value at the **current** solution.
If l+k=c is held then l k=l(l+c)=(1+c)l. In all three
cases the chosen equation becomes affine; apply Section 2
again. This is a genuine change to the problem: one
chosen value can make many other product records linear
or separate long chains of controls. Do not retain that
value when returning from this call.

For any two solutions, at least one of the three choices
agrees in value: the two differences are either equal or
one is zero. On such a choice both calls obtain precisely
the same new system, though usually with different witnesses.
There is no guess of an unknown second solution. The
chance of a common restriction is >=1/3, and is one if
the two local pairs agree. Crucially this is for a chosen
equation, not an assertion of simultaneous agreement of
independent choices on every visited product.

## 3. Exact kernels and polynomial scheduling

A **single descent** uses (L2) once in a component, then
recursively one descent on each resulting component, until
all remaining variables are affine and uniformly resampled.
Always carry the new witness back by the inverse changes
of coordinates. Each cut removes at least one product.
All branches in one descent together have at most m such
cuts for m initial product equations.

At budget zero use this single descent. At budget b>0,
in a connected component of m products do one cut (L2).
After affine elimination and splitting, resample free
coordinates and update each component j of m_j>=1 products
independently, **repeating** its budget b-1 update

    R_j=ceil(12 log2(2m/m_j))

times, passing the resulting witness forward. A call on a
system already split at entry simply takes the independent
product of its connected-component calls at the given budget.
An affine system is always sampled exactly. If desired at
the root repeat separately per connected component
16(n+1)^2 times; this equals repeating the product kernel.

For each fixed choice in (L2), the two possible values
partition the solution set. The recursive step is within
the selected cell. It is a product of powers of symmetric
stochastic matrices on the free coordinates and components
of that cell. Its pullback is symmetric, since the maps to
that product are bijective, and repetition counts depend
only on the cell. The direct sum over cells is symmetric;
so is averaging over (L2). Induction proves reversibility
for uniform satisfying assignments. There is also strictly
positive transition probability from every solution to
every other in one update: follow a shared choice at each
cut, and use induction or an affine resample at the end.
In repeated updates one may hold at the desired solution.
These statements refer to the ideal fair trinary kernel.

All work has a fixed polynomial bound in N,s for fixed C.
To see why the repetitions do not give n^O(n), count nodes
in a connected call of m>=1 products by O(40^b m^2),
including the terminal single descents as O(m) nodes.
Indeed R_j<=25m/m_j and sum m_j<=m-1, so that
sum R_j m_j^2<=25m^2. The count also holds summed over
initial components. Each node has a polynomial bound using
the original ambient dimensions and standard binary linear
algebra. Here 40^(C n)=N^(C log2 40). Generate each trinary
choice from two bits with rejection of one symbol and
(n+1)^2 tries. One can preallocate the full node bound,
including dummy draws, and stay at the original state of
the attempt on any exhaustion. This gives a mixture with
identity of negligible weight, preserving symmetry and
all-tape exactness. This is a new bounded update, not
rejection until a second realization is found.

## 4. What comparison can actually be proved

The following analysis specifies a remaining obligation for
the algorithm; no empirical or cryptographic premise. In a
connected call on any two solutions, a **shared cut** is a
choice in (L2) with the same held value. Call a pair settled
at budget zero if the two solutions are equal, or if their
single-descent output laws coincide (in particular this holds
on an affine system). At positive budget a sufficient
recursive condition is that some shared cut leads only to
components in which **all** solution pairs are settled at
one smaller budget. For a common call on a full system use
this condition separately on its components. A purely
structural sufficient version is that the maximum depth of
successive connected product cuts, over all consistent
branches, is <=C n. This is not a bound on total products.

For a settled connected pair there is a coupling of one
update at its stated budget meeting with probability >=1/4.
At zero this is immediate. Otherwise choose the same
orientation in both calls. With probability >=1/3 use the
designated shared cut. Within its j-th remaining component
all witness pairs meet with probability >=1/4 per child
update; use identical coins after meeting. Failure after
the repetitions is at most

    (3/4)^R_j <= (m_j/(2m))^2.

Summing gives <=1/4. The parent therefore meets with
probability >=(1/3)(3/4). If this holds for all pairs at
each root component, the final failure probability is at
most m(3/4)^(16(n+1)^2), plus the negligible finite-draw
cost. Thus under that sufficient condition the entire
output compares statistically, including both known inputs,
unequal lengths and polynomially many calls. The proof
never needs to run the coupling, know a second spelling
or enumerate all possible transcripts.

For a small illustration of the simultaneous move, in two
coordinates with w=l k and no further restrictions, fixing
l+k=1 lets the update change (l,k)=(1,0) to (0,1) and back
while keeping w=0. Holding either one input would separate
these two solutions. A direct product of arbitrarily many
such triples has a one-cut depth per component, even though
requiring every copy to choose this same line at once
would cost a factor exponential in the number of copies.
The component repetitions are essential here. On the other
hand, conditioning once on a common line does not guarantee
a meeting if the solutions in that cell still differ.

## 5. Charge only actual script freedom

There is a useful implementation choice specific to the
supplied spelling. Encode each of s gate slots by

    w=ceil(log2(1+n+n(n-1)+n(n-1)(n-2)/2))

bits naming one gate or identity. Map out-of-range codes
to identity. Compute all gate-match flags by products of
the corresponding literals and use those mutually exclusive
flags to control the occurrences of Section 1. This is a
binary acyclic computation on d=s w free bits with all other
inputs fixed. Introduce explicit intermediate variables, as
before. Run the same issuer on the code bits AND their
execution variables, printing just the selected gates in
order. The constant-length code includes arbitrary padding
of a shorter source. Detailed balance is now for codewords,
not for the earlier optional assignments.

Use the following deterministic pivot order. Totally order
all the product computations topologically, choose the
earliest still unresolved product and, inside any recursive
component, keep the induced order. At most d line cuts
are needed in a single descent over **all** components,
regardless of the number of records. To see the key point,
the inputs of the earliest unresolved product are affine
functions of the code bits on the present affine space,
since every earlier product already satisfies its exact
equation there and has affine output on its reachable
inputs. For the latter assertion the projection to its two
inputs is affine. If that projection were full, an affine
section of it followed by the output coordinate would
compute binary AND affinely on both inputs, impossible.
On a proper affine subspace the product is affine. Thus
**each** option of (L2) is a nonconstant affine function
of code bits on the current space. Fixing its value lowers
the dimension of the projection of the affine space to
the code by at least one, independent of any additional
decrease from propagation or the endpoint equations.

For the count across branches, interleave the cuts of
distinct components by earliest topological index. They
impose restrictions on separate direct factors. All
can be regarded as cuts of the same ambient affine space
before pulling it back; the interleaving changes neither
the choices nor the child problems. Hence the decreases
telescope on that single projection. This argument counts
one descent, not the repetitions of Section 3.

One can add free linear consequences before choosing the
next product. For example reduce every remaining equation
to its multilinear quadratic coefficients on the current
affine coordinates. Eliminate on all degree-two columns,
impose every resulting affine consequence, and reapply
the earlier elimination until stable. Use this rule
within each current component. All true states survive;
the proof is just linear combination of identities on
binary points. The emitter still needs the starting
assignment in order to choose the cells. This step may
force script bits without making any line choice.

**First gap for unrestricted B.** I cannot prove that the
remaining coupled choices can be settled within the stated
budget or that the actual bounded update contracts enough
by other paths. Even s w can be polynomially larger than
C n, and a single code bit affects many records. Even full support
and detailed balance do not supply the missing rate. This
issuer operates on arbitrary supplied words and gives
perfect utility; its full comparison, including for Q215
if used as the private input to (215.6), is unresolved.
