# Opposite pairs: fit an address-dependent response along the word

21 December 2026 on 146675c with direct drafts.
[Checkpoint](path-gram-checkpoint.md), [path Gram search](path-gram.md),
[two fibers](two-fiber.md), [Q205](../unlabeled-pairs.md).
**Constructive algorithm, local exit theorem and unconditional
global witness. The general search guarantee is open.**

This second search does not need a pathwise normalization
certificate. Instead it learns tables of unbounded real numbers
from the unlabeled pairs alone, weighting the table norm by
**where the endpoints go on that word**. It uses a penalty
for mean response to permit clipping. The rounding proof
is for the requisite two-fiber laws. The fit, including
renewal of its features, uses no membership in the fibers.

## 1. Data and statistic

Use the opposite task in two-fiber Section 4 with

    alpha=1/256, nu=1/128, J=2^floor(63n/64),
    L=2^floor(n/8), tau=2^(-ceil(n/8)), rho=2^(-floor(n/32)).

These meet (F1); N=2^n. Use all h consecutive positive
distinct-wire n-wire NOT/CNOT/Toffoli letters with internal
no-op, independently uniform over the alphabet G. Here h
can be the original fixed polynomial bound, eventually
<=L/2, and the same algorithm works with any enlargement
up to that limit. The resulting product W on path w acts
rightmost first. Use t, k, m, b_x and i_x from path-gram
Section 1, e.g. m the largest power of two <=L/n^10.
Try all heading wires. Denote the 2J observed ends by E.
For a real m-vector v on path w define

    F_v(x)=b_x v_(i_x),      l_w(v)=mean_(x in E) F_v(x),
    P_w(v)=mean_(x in E) F_v(x)^2,
    A_w(v)=-mean_pairs F_v(x) F_v(y) - 2 l_w(v)^2,
    B_w(v)=P_w(v)+||v||_2^2/m.                                  (O1)

The statistic is the ratio

    R(u) = E_w A_w(u(w)) / E_w B_w(u(w))                         (O2)

on nonzero table-valued functions of paths. Both forms
are homogeneous and -3 B_w<=A_w<=B_w. The second term
of A is a **penalty**, not empirical covariance centering.
Using a penalty also controls the raw opposite-pair score
after clipping an asymmetric response.

In any polynomially represented linear search space of
vector-valued automata as in path-gram, **maximize (O2)**.
All entries of both quadratic matrices on coefficients
are obtained by joint two-point contractions including
the different pairs of ends in the mean squared term.
Keep an independent basis by the B form. Test any
rational lower level c by a positive direction of A-cB
via signed symmetric elimination. Bisection in [-3,1]
with a stored successful direction returns a rational
answer within any inverse-poly(N) tolerance of the best
ratio, in polynomial work. Include one nonzero initial
direction in case the bottom endpoint is attained. Bit
bounds follow by direct contractions, elimination and
the polynomial number of bisection bits. There is no
constraint tying the size of v on one w to any other w.

If R(u)>=2 rho, maximize the conditional mean of
A_w(u(w))-rho B_w(u(w)) one letter at a time. This
produces an actual w with B_w>0 and A_w>rho B_w.
The numerical size of the probability of w does not
enter. The following is why the next step can use
this ordinary pencil instead of a per-word SDP.

## 2. A table always rounds on the simultaneous event

For the proof only let a,d be respectively the half-sum
and half-difference of the two conditional population
means of F_v in two-fiber, and P its class-balanced
second moment. Write eps=2^(-floor(n/4)). Except with
negligible probability, simultaneously for **all** the
literal paths, heading wires, bank subsets and all
tables |v_i|<=1,

    |l_w(v)-a|<=eps,   |P_w(v)-P|<=eps,
    |-mean_pairs F_v(x) F_v(y) - (d^2-a^2)|<=eps.               (O3)

To see this use the inclusion rounding of two-fiber and
the random cross pairing. For the last estimate, order
the pairs from the first class to the second in the
proof and allow *different* sign tables on the two ends.
The product of population means is the reference before
negation. The two empirical means and the average product
about its conditional mean obey the bounds in two-fiber
with tolerance eps/4. The number of tests is bounded by
exp(O(h log(n+2)+n+m)), whereas J eps^2 has exponent
63/64-1/2>1/8. A bilinear expression on two cubes is
bounded by its maximum absolute value on pairs of
vertices, by taking independent mixtures. Then take the
same real table at both ends. The first estimate is
linear; the second uses the same argument on tables of
v_i^2 with b_x omitted. This proves (O3) without
independence between the learned table and the data.
It does not require the search to see the ordering.

Normalize the selected table v by B_w(v)=1. Then
||v||_infty<=sqrt(m), so after scaling (O3) gives

    P<=1+eps m<=2,
    d^2-3 a^2 >= A_w(v)-5 eps m >= rho/2.                      (O4)

Indeed |l_w|,|a|<=sqrt(m) before clipping and eps m=o(rho).
Put T=64/sqrt(rho), and clip v to [-T,T] to get v'.
Both means a,d change by at most P/T<=2/T since the
pointwise absolute change is <=F_v^2/T before scaling.
In particular both changes are <|d|/16. With the new
means a',d',

    (d')^2-(a')^2 >= ((15/16)^2-(1/sqrt(3)+1/16)^2) d^2
                    >= rho/8.

Use the table z=v'/T in (G4) of path-gram. For these
bounded entries the negative pair product on the actual
sample is >=rho/(8 T^2)-eps by (O3). The random affine
rounding loses O(m/N)+O(2^(-3n)), even when two ends
have the same bank label. For equal nonheading addresses
the gain is one. Square roots in the normalization and
in T can be approximated by rational bisection to the
stated final precision using polynomial bit bounds;
clipping is continuous. The resulting expected literal
gain exceeds 4 tau eventually since rho^2/tau grows
exponentially. Use the same length budget and checked
repetitions as (G4). All outputs on arbitrary panels are
checked, but only the specified draws have the implication
from (O2) proved here.

## 3. Renew the model across its entire length

Here is a concrete adaptive search, not just testing
one public span. For a fixed integer C>0 use width
D=N^C. Set

    u(w)^T = M_1(w_1) ... M_h(w_h) V,

with initial row dimension one and m output columns,
padding smaller widths by zeros. Use e.g. a constant
all-ones start, individual propagated addresses and
independent random sign entries (test for zero norm)
as separate runs. Use any polynomial number of starts.
For each current model try **all contiguous windows**
of <=floor(C n/ceil(log2(|G|+1))) letters, also allowing
the final V in the last window or alone. At a window
of length j, allow a completely independent real matrix
for each of the |G|^j substrings between the two exposed
bonds, ignoring the old internal tensors. The associated
table is linear in all those entries; left and right
functions still see the whole outside path. A basis is
obtained by fixing the substring and a single unit
matrix entry. Solve (O2) in this full space.

To stay at the same width, at a step use the longest
window in the cap whose **actual two outside ranks**
admit direct expansion within D, or try all such windows.
In detail with left rank p and right rank q0 (m when
ending in V), at each interior split j' require

    min(p |G|^j', q0 |G|^(j-j')) <= D.                         (O5)

If ending in V include the final split j'=j as well.
The new arbitrary table has this ordinary unfolding
rank bound. Store by successive exact row factorizations
of unfoldings, or store the prefix index up to the
changeover and the suffix index backwards thereafter
with the actual tensor at the crossover letter. For
ending in V with the prefix index retained throughout,
place the table in V. There is no rank requirement for
a single letter alone, so every site is always tried.
The stationarity statement below only concerns the
windows actually allowed at the final representation.
Try shorter windows as well, not only a maximal one.

Set eta=rho/16. Recheck the whole ratio after each change.
Exit for (O1) extraction as soon as the ratio reaches
2 rho. Otherwise fit the windows to within eta/4.
Whenever the proposed ratio exceeds the old one by
>=2 eta, replace the window and round as below at
ratio cost <=eta/4. Restart the scan. Use fixed ties.
Every committed update gains >=eta, so at most 4/eta+1
updates are possible. At a full stopped scan no allowed
replacement improves the ratio by 3 eta. This conclusion
is simultaneous over arbitrary real replacements of all
the entries of each such window. It does not assert
joint optimality across overlapping windows.

### Keeping finite precision after a replacement

Normalize the model by a power of two to have
1<=E ||u||_2^2<=4. Before rounding, change bases at
each bond using the original prefix columns as functions
of the uniform prefix. Keep independent columns and
orthogonalize and scale to give Gram matrices between
I and 4I, as in path-gram. Only the prefix at that
bond is used for this calculation, not a numerically
rounded predecessor. Each new column at site j and
fixed letter is an exact linear combination of the
new preceding columns: by definition their span is
the original prefix span. Compute the coefficients by
inner products. Use the same calculation at V. All
pre-round coefficients have polynomial bit cost from
the old representation and its single window update.

For the resulting matrices, denoting the prefix
Grams by C_j,

    mean_g M_j(g)^T C_(j-1) M_j(g) = C_j.

Thus every letter matrix has operator norm <=2 sqrt(|G|),
and V has Frobenius norm <=2. Round each entry to a fixed
dyadic mesh so each matrix changes in Frobenius norm by
at most

    eta / (1024 m (h+1) (3+2|G|)^(h+1)).

This costs polynomial bits even if h is polynomial in
N. By product telescoping the function changes by
<=eta/(1024m) in root mean squared Euclidean norm.
The B norm of a change is at most sqrt(2) times this;
the original B norm is >=1/sqrt(m). By -3B<=A<=B
the ratio on unit B vectors is 6-Lipschitz in B norm
(diagonalize the whitened form), and normalizing costs
at most twice the relative perturbation. Thus the
ratio charge above is safe. Minimize exact ranks before
a scan if desired by the same basis procedure applied
from either end, with evaluations still made from the
fixed mesh representation. This prevents a denominator
recursion across adaptive steps.

### Scattered reads and an unrestricted-width exit

The following variant enlarges the actual stopping test.
At each scan take

    p=floor(C n / ceil(log2(2+h |G|))).

List every restriction of <=p of the h letters to prescribed
values. There are <=(1+h |G|)^p such restrictions (include
the empty one). They need not be consecutive. For each
allowed window multiply its entire linear family of trial
responses by each such indicator. These are still vector
automata: zero disallowed letters even in the middle of
the freely replaced substring. Also include the unchanged
model times those indicators. Fit the pencil separately
for every resulting family. Each answer has a representation
within D by making the replacement as before and then
zeroing the indicated transitions. Keep every nonzero
family in the test. This costs a fixed polynomial factor.

In addition fit **one pencil on the sum of all the families**,
also including the windows failing (O5) in this last solve.
For these use explicit substring indices, of polynomial
width because |G|^j<=N^C. The sum uses direct sums, not
products over the windows. The linear combination can
interfere on a given path. If it reaches 2 rho, take the
literal exit immediately. This calculation needs no
width-D reduction; (O1) extraction and (G4) do not print
the intermediate model. Otherwise the separate
width-preserving fits can still make updates. Retain the
same eta/4 accuracy and restart rule.

At termination without a pencil exit, even with arbitrary
adaptive decision trees reading <=p sites, and at each leaf
choosing a different window and different real entries,
the best ratio is <2 rho+eta/4. Indeed every transcript
is a restriction in the list (discard inconsistent repetitions)
and the leafwise response is a linear combination in the
joint solve. There is no need to guess one tree in advance.
For trees using only windows passing (O5) the stronger
bound R(current)+3 eta holds as well: the leaf indicators
are disjoint so the ratio of the combined answer is the
B-weighted mean over leaves with positive B, each tested
by the separate fits. These claims concern the current
outside tensors, not arbitrary fresh products of h
unrelated matrices. This variant explicitly tests changes
of support and can activate rare outside restrictions,
but cannot freely rebuild outside tensors that vanish
on all of their required continuations.

## 4. Where the promise enters and where it stops

For **every promised panel**, even outside the sampling
law, the global model of Section 3 has ratio at least
1/2. Indeed take the actual short sign with heading t,
use its padded spelling w* in the proof, and take
u_i(w)=1_{w=w*} at every label. This is a width-one
model. On w* the pair products are -1, the empirical
mean is zero and B=2. The rare probability cancels
exactly in (O2). This observation would not be sufficient
for a search with a fixed set of polynomially many
supplied parameter vectors. Here all sites are actually
allowed to change to arbitrary functions of their
letters during fitting.

The conditional conclusion for the two-fiber laws is:
if one of the searches reaches 2 rho with inverse-poly(N)
probability at every required draw law, then (O3) and
the literal rounding give the opposite-pair procedure
needed for (F1). In particular one need not recover the
witness, nor force the learned model to be positive.

The first missing step is a global progress argument.
Replacing all sites by the witness is not among the
local improvements. Even width-one models can put zero
mass on a pattern outside the changed sites; changing
that window cannot move that mass. Thus local optimality
alone does not compare the returned value with the
width-one global certificate. I do not have a proof of
coverage for the proposed starts or the unrestricted
comparison conclusion.
