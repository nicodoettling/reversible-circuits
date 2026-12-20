# Q68: rare marginal path bounds and unrelated signal banks

20 December 2026. **Keep, restricted author proof.** [Checkpoint](cap-patterns-checkpoint.md).
[Q68](../slice-cap.md), exact alternative of [Q67](../random-slices.md).
Only known Boolean tables. No assumption, no coded predictor needed.
The new closure is **adaptive conjunction queries before** the bank:
each attained path can then have its own unrelated low-degree signals
and arbitrary deep final computation. The path count and the separate
bank bounds can even hold on *different rare events*.

## 1. Statement

Use N=2^n, z=floor(a n), p=2^(-ceil(kappa n)) as in Q68. All constants
below are fixed; use strict slack and rational choices. Let T be one
bit on n inputs. An existential decision tree asks, adaptively, whether
all equations in a list of binary degree <=D vanish, D>=1 fixed.
There is no bound on the number of equations, path length or number
of formal leaves. At terminal path i use an arbitrary function f_i
of a tuple Y_i of binary degree <=k signals on the original input,
k>=1 fixed. One may also allow the per-value polynomial-length lists
of o(z)-degree tests and answers of [issue-patterns](issue-patterns.md)
Section 1. The bank and all processing can depend on the entire path.
They need compute T only on that path.

For positive alpha,beta,e,c,tau require

    beta + e + k alpha/2 < c < 1/2,
    tau < (beta/2)^D e / (2 D ln 2),       3 tau < 1-H2(c).      (1)

H2 is binary entropy in bits. Two sufficient versions:

* **Joint.** With probability >=p on a uniform affine injection F,
  at most 2^(tau z) terminal paths occur on its image and each uses
  at most 2^(alpha z) different bank values there. Can ignore up to
  2^(sigma z) addresses of this slice for any fixed 0<sigma<H2(beta).
  In fact the whole witness can be chosen on that slice alone, in
  the z address variables, with uniform bounds.
* **Separate.** The path-count bound holds with probability >=p.
  For *each path separately*, with probability >=p at most
  2^(alpha z) bank values occur on points of that path in the image.
  Empty intersections count as zero. No joint event required. Here
  additionally require

      tau + max(alpha,kappa/a) < sigma < H2(beta).                (2)

  Use the same fixed tree and banks for these marginal counts, not
  fresh witnesses selected after seeing F. No ignored points needed
  in the hypotheses of this version.

**Conclusion.** Bounded poly(N) generation from T,F alone. Exact
whole-product five-state length 2^((1-gamma)z+o(n)) on successes for
any 0<gamma<min(1-H2(c)-3 tau, H2(beta)-sigma), success >=p in the
joint version and 1-o(1) in the separate version. For example

    a=1/4, b=7/16, kappa=1/8, D=1, beta=.16, e=.02, c=.49,
    tau=1/25000, sigma=.62, gamma=.0001

allow alpha=.60 for k=1 or .30 for k=2 even in the separate version:
H2(.16)>.63, 1-H2(.49)>.00028. In the joint version one can
instead take k alpha arbitrarily close to one by reducing beta,e,tau.

This includes polynomial Boolean circuits with a long adaptive switch
prefix: given the earlier responses, the current data can be an
arbitrary affine relabeling of the input, switches can check arbitrarily
many affine equations on it, and on exit the responses can program a
new dense quadratic bank and an arbitrary polynomial circuit on it.
For example m switches with <=s positive responses per input have
at most sum_(j<=s) binom(m,j) traces (pad early stops by negatives).
For m<=n^A, A>=1, even s=floor(tau z/(2 A log2 n)) fits eventually.
The test matrices can change after every positive or negative answer.
Neither expanding all negative edges nor pooling all the exit banks
is charged: their union can include every raw input bit. This is a
sufficient class, not a lower bound against other table methods.

## 2. Issuing on a good slice

Work on the z-bit cube; affine substitution never increases degree.
Allow poly(n) factors on the two pattern counts, important below.
Let E be the ignored set. Ignore empty paths on its complement.
Order the remaining L paths by positive child first. For path i let
B_i be the conjunction of **only its positive tests**, each with
the equations specified by that path's own prefix. On a nonignored
input the first true B_i is its actual path: an earlier path requires
yes at the first differing decision where the input said no.

Use the deterministic full-space pair procedure of issue-patterns
Section 2 on u=T composed with F. At each round on residual R solve

    P u = Q on R,       deg P,deg Q <= floor(c z)

and delete the union of possible P=1 supports. The issuer does not
know any path, Y_i or E. On any subset of an individual nonignored
path, the local version clears in poly(n) rounds at degree <=c0 z
for any k alpha/2<c0<c-beta-e. Indeed (I3)-(I6) there apply to
every subset, including after restriction, with a little slack on
alpha absorbing polynomial factors. For plain f_i one may simply
restrict the two coefficient columns (P,Q) on the patterns to degree
slightly above alpha z/2 in Y_i. Before restriction each pattern has
one free coefficient, afterwards the total codimension is o(number
of patterns) by (I3). At least half the patterns therefore have a
nonzero projection and disappear at once. No union over the banks.

Here is the extra step needed for the adaptive prefix. At the start
of a block of L times the local round bound, fix the current R and
put d=floor(beta z). Write H_d(S) for evaluation rank of the degree
<=d monomials on S. For existence only, replace each B_i by a
polynomial C_i of degree <=e z using floor(e z/D) independent tests:
each checks that a uniform binary combination of all its equations
is zero. Multiply their zero indicators. Errors are false positives.
On the current survivors S of the false side, one more combination G
gives

    E H_d(S intersect {G=0}) <= (1-(beta/2)^D/2) H_d(S).

Indeed G times degree <=d-D functions contributes rank H_(d-D)
on {G=1} in the kernel of restriction to {G=0}. Each row in a
fixed degree-(d-D) basis on S lands on the one side with probability
1/2. By [compose](compose.md) Section 2 the ratio H_(d-D)/H_d
is at least M_(d-D)/M_d, where M_j sums binom(z,i) through j.
Each step M_(j-1)/M_j >= j/(z+1) >= beta/2 eventually in this
fixed window. This also handles dependent equations and empty
false sides. Thus by (1) some simultaneous choice has union of
error sets in R of rank <=H_d(R)/4, by summing expected ranks.

Let Z in R be the degree-d row span closure of those errors and
E intersect R. Then H_d(Z)<=H_d(R)/4+|E|. For each x outside Z,
some degree <=d mask U_x is one at x and zero on Z. In path order
run the local reasoning on the remaining points outside Z of that
path. Multiply both members of each local pair by U_x C_i when
proving removal of x. On Z both vanish; earlier paths outside Z
are already gone; on later paths C_i=0. Thus the multiplied pair
is globally valid and fits the cutoff. The global process deletes
at least all locally removable points in these rounds. It need
not actually print any of these witness pairs. Extra deletions
only relax the next equations. After the block all survivors lie
in Z, and the next block can choose entirely new approximations.

After z+1 blocks the residual has rank <=1+4|E|/3, since the
initial rank is <=2^z. Its cardinality is at most

    (1+4|E|/3) 2^z/M_d <= poly(n) 2^((1-H2(beta)+sigma)z).

Translate a fixed set of M_d independent cube rows uniformly by XOR:
independence persists and expected intersection proves the inequality.
The modal binomial term gives the last bound. Repair every remaining
one by an exact point test, default zero. This also handles possible
stalling and completely arbitrary bits on E.

Each round keeps <=z+2 pairs by deterministic conditional expectation.
Use first hit, plus disjoint residual point repairs. By (I2) the
literal length is at most

    poly(n) [ 2^((H2(c)+3 tau)z) + 2^((1-H2(beta)+sigma)z) ].

Here the cubic counts physical copies in the first-hit clauses; no
sharing of a guard program is assumed. The residual point tests are
XORed separately, not multiplied by the number of pairs. Cap rounds
and price publicly with slack, check the exact product on every
address, blank on failure. All solves and checks take poly(N) time.

## 3. How much does a rare small range buy?

**Fixed-label lemma.** Let A be *any* fixed labeling of the n-cube,
not necessarily low degree. Suppose at most L labels occur on a
uniform affine z-flat with probability >=p. For any fixed

    max(lim sup (log2 L)/z, kappa/a) < v < 1,

the K=ceil(n^2 L) most frequent global labels cover all but
2^(-(1-v)z) of the cube eventually. Ties are arbitrary. All estimates
are uniform in the labeling. In particular a rare event cannot be
explained by an exponential compression of a diffuse bulk. The
conclusion permits a tail; it does not assert identical supports.

**Proof.** Suppose the missing mass is delta>2^(-(1-v)z). For
probabilities q_j of the labels, give label j weight
w_j=min(1,delta/(K q_j)) on its support. The mean weight m is >=delta:
either K labels reach the cap or all the tail is uncut. For two
independent global points the weighted same-label probability is

    sum_j (w_j q_j)^2 <= m delta/K <= m^2/K.

On a random flat the mean weight has variance <=m 2^(-z), since
distinct addresses sample without replacement. Thus the probability
its mean falls below m/2 is <=4/(m 2^z)=o(p). With probability
>=p/2 we have both mean >=m/2 and at most L labels.

Sample t=ceil(2 n/log2 n) ordered pairs of independent uniform
addresses. Score the product of all weights if each pair agrees in
label and all 2t addresses together are affinely independent; zero
otherwise. On a good flat of mean m' the unrestricted next-pair
score has expectation >=(m')^2/L by Cauchy. Given an independent
prefix, either new point lying in the affine span of its predecessors
costs at most 2^(2t-z) m' per point: bound that point's weight by
one and average the other. The first point needs no check. Since
2^(2t-z) L=o(m), each step contributes at least m^2/(8L).
This lower bound holds after every surviving prefix. Hence the
overall expected score is >=(p/2)(m^2/(8L))^t.

Conversely, conditional on independence, the images under a uniform
F are a uniform affinely independent tuple in the n-cube by basis
extension. Independent global samples meet this condition with
probability >=1/2 eventually, by the same span count. The score is
therefore <=2(m^2/K)^t in expectation. This would give
p<=4(8L/K)^t, impossible since the right side is 2^(-4n+o(n)).
The weights are only a proof device, not issuer inputs.

**Separate version.** Choose max(alpha,kappa/a)<v<sigma-tau.
Apply the lemma to the path label with max(tau,kappa/a)<v0<sigma.
Keep poly(n) 2^(tau z) paths. For each kept path apply the lemma
with v to its own bank label, using one dummy elsewhere, increasing
L by one. Keep poly(n) 2^(alpha z) values per path. The global bad
fraction is at most

    2^(-(1-v0)z) + poly(n) 2^(tau z) 2^(-(1-v)z).

This is a deterministic union bound on masses, not on success
events. By expectation and Markov a fresh F contains <=2^(sigma z)
bad addresses with probability 1-o(1). Section 2 now applies.

**No tail for one fixed low-degree bank in a useful range.** Suppose
the label itself is the tuple Y of degree <=k, L=ceil(2^(alpha z)),
and max(alpha,kappa/a)+k alpha/2<1. Then its *entire* global range
has <2K values eventually. Choose v as above and r=ceil((alpha/2+
lambda)z) for small fixed lambda>0 with k r<(1-v)z. If there are
2K values, take that many including the top K. Degree <=r polynomials
on the patterns have rank >K by (I3). Some such polynomial vanishes
on the top K but not everywhere. Composed with Y it has weight at
most 2^(-(1-v)z) by the lemma. Yet a nonzero binary polynomial of
degree <=k r has relative weight >=2^(-k r): fix every variable
outside a highest-degree monomial arbitrarily; its coefficient
survives and at least one assignment gives one. Contradiction.
Thus here even the all-slices bank bound follows with polynomial
slack. This last argument does not apply to a path indicator times
a bank, to banks selected on the slice or to arbitrary correlation
with a coded table.

## 4. Interface and limits

All program letters are constants or selected by one address bit,
rightmost first; the whole product is identity or the fixed 5-cycle
on all states. The table, F and fixed ties determine everything,
including rejection. Thus the joint blanked law is identical on
equivalent spellings. For polynomial positive n-wire NOT/CNOT/Toffoli
words with distinct wires, apply per coordinate of both orientations
as in Q67; under the hypotheses for those bits [Q68](../slice-cap.md)
gives its December B handoff including the finite conventions. For
ordinary circuits this is just a scalar result. In particular the
proof does not require that a Boolean witness itself be reversible.

One path, no tests, or one constant bank causes no degeneracy. If
the full address is the bank with k=1, alpha=1, (1) fails. The
missing unrestricted step is a reason for arbitrary short sources
to admit such a small adaptive path set and terminal banks, or an
alternative source of short exact readers. No claim for general
polynomial circuits or necessity for the weak coded task.
