# Components of compact identity-circuit heat baths

Date: 2026-12-13. Status: **proved by the arguments below**, with correlated
internal analytic review and exact finite checks. No external certification
or literature novelty is claimed. Exact component counts in general remain
**unresolved**.

## Model

For a finite alphabet S_n of distinct semantic gates on n binary wires, let

    Omega_S(n,m) = { (g_1,...,g_m) in S_n^m : g_1 ... g_m = I }.

Products act rightmost first. No initialized ancillas are used. The target
is uniform on this set. Fix b>=2. The kernel holds with probability 1/2;
otherwise it chooses k uniformly in 1..min(b,m), a nonwrapping contiguous
window uniformly, and a uniformly chosen same-product length-k replacement.
At m=0 it holds. Singleton updates do nothing for distinct semantic gates.
Any state-independent positive probabilities with the same moves yield the
same components. Detailed balance follows from identical forward and reverse
conditional fibers. It does not imply irreducibility.

The lower bounds below also hold if some window lengths are omitted. For
exact component sizes, pair moves suffice; they can be simulated inside any
available larger window by leaving its other factors unchanged. In
particular the statements apply to {3,4,5} on our examples with m>=5.

## 1. Toffoli and NCT: factorially many components at linear length

Let S_n be ordinary positive two-control Toffoli, NCT, or either alphabet
with one idle gate adjoined. Fix an integer d>b and let r_d be the order of
the following circuit on a selector z and d distinct data wires:

    V = T(z,v_0 -> v_1) T(z,v_1 -> v_2) ... T(z,v_(d-1) -> v_0).

Set L_d=d r_d and q=floor(n/(d+1)). For q>=1, at m=q L_d,

    #components(Omega_S(n,m)) >= (qd)!.

With pair moves, each of these explicitly constructed components has exactly

    m! / (L_d!)^q

words. At m=t q L_d for any positive integer t, the same count of components
holds, with component size m! / ((t L_d)!)^q.

For d=b+1 fixed, r_d and L_d are constants independent of n. Thus

    m=Theta_b(n),
    #components >= exp(Omega_b(n log n)).

An elementary alphabet-size bound gives at most |S_n|^m=exp(O_b(n log n))
words at these lengths. Hence the logarithm of the **total** component count
is Theta_b(n log n) along this family, although its exact count is unknown.
Doubling every module supplies even lengths with the same conclusion.

### Disjoint-path rigidity

Consider disjoint registers, each with a selector z_j and data wires. In
register j take a short directed path of Toffolis with common control z_j.
Let a word of total length k interleave these paths, retaining each path's
order. Suppose no path closes its data cycle. Its endpoint changes exactly
k distinct coordinate functions. Each changed target v has final value

    x_v + z_j x_pred(v).

Any length-k NCT-plus-idle implementation must target all k changed
coordinates. As each elementary gate changes at most one coordinate, every
slot targets one of these coordinates, each exactly once. No selector or
spectator is targeted, and no idle occurs. At every intermediate point each
coordinate equals either its original value or its specified final value.

At the unique gate targeting v, the toggle as a function of the original
input must equal z_j x_pred(v), which is one on exactly one quarter of all
inputs. Intermediate circuits are permutations and preserve the uniform
input law. A NOT, CNOT, or ordinary Toffoli toggles with probability 1,
1/2, or 1/4 respectively. Therefore every factor is Toffoli.

The factor targeting v must use z_j as a control. All selectors are
untargeted, so every intermediate circuit restricts to a bijection of the
slice z_j=0. If both controls avoided z_j, their values would jointly attain
(1,1) on this slice, causing a nonzero toggle. The required toggle is
identically zero there, a contradiction.

On the slice z_j=1, the other control must equal the original variable
x_pred(v). Among all intermediate coordinates, only the predecessor itself,
before it is targeted, can equal this variable. To see this explicitly:
untargeted coordinates are distinct original variables (or the constant
selector z_j=1); targeted coordinates in register j are x_w+x_pred(w);
targeted coordinates in another register are x_w+z_l x_pred(w) using
variables disjoint from register j. None is the required single variable.
Consequently each factor is the prescribed Toffoli, and every successor
target must be acted on before its predecessor target. This forces the
original path order in the written, rightmost-first convention.

The entire factorization fiber therefore consists exactly of interleavings
of the same register paths. Conversely these interleavings have equal
product because different registers are disjoint.

### Closed components and counting

Fix q selector wires and qd other data wires. Partition and order the data
into one ordered d-tuple for each selector. There are (qd)! assignments.
On each register use W_j=V_j^(r_d), an identity word of length L_d. Their
concatenation is an identity of length q L_d.

Consider all shuffles of W_1,...,W_q that preserve each register's internal
sequence. In any window of at most b gates, the projection onto each
register is a contiguous segment of its periodic cycle of length at most
b<d. It is a proper path. Disjoint-path rigidity shows that every legal
replacement is another such shuffle. This establishes closure after any
number of updates, including overlapping updates.

If pair moves are allowed, adjacent cross-register gates commute, and these
swaps connect every order-preserving shuffle. Thus the closed set is exactly
one component. A word identifies each gate's register by its fixed selector,
so different interleavings give different literal words. The component size
is the multinomial m!/(L_d!)^q, even though gates repeat within a register.

Different data assignments yield disjoint components: projecting onto a
selector's gates recovers the first cycle's ordered target sequence and
therefore its entire ordered data tuple. Replacing W_j by W_j^t preserves
all these arguments. This proves the theorem.

### Singleton strengthening at a second compact length

For any b<d<=n-1 fix one selector and choose an ordered d-tuple among the
remaining n-1 wires. The resulting W=V^(r_d) is frozen: every permitted
window is one path with a unique factorization. Therefore at m=d r_d,

    #singleton components >= (n-1)!/(n-1-d)!.

Here r_d<2d 2^d. Indeed V is identity on z=0 and an invertible linear map
on d data bits on z=1. If its minimal polynomial has distinct irreducible
factors of degrees e_i and multiplicities a_i, its order divides
lcm_i(2^e_i-1) times 2^ceil(log_2(max_i a_i)). The first factor is <2^d
and the second is <2d.

Choosing d=floor(log_2 n)>b gives m<2n(log_2 n)^2 and at least
exp(Omega((log n)^2)) **isolated** states. This is separate from the
stronger number of generally nonsingleton components at linear length.

For b=5, d=6 gives r_d=21 and L_d=126. Thus on seven wires there are at
least 6!=720 isolated words at length 126; on n>=7q wires there are at
least (6q)! components at length 126q. The order and all 720 singleton
witnesses were checked, with direct controlled replacement fibers through
length three and the analytic proof supplying lengths four and five.

## 2. Every fixed-arity reversible gate still admits many components

Fix arity a>=3 and let A_a(n) contain every distinct permutation supported
on at most a wires, including I. Here support includes both changed and
control wires: a gate on S acts only on S and its action depends only on S.
Put L=b+1 and h=(a-1)L. There is a constant M_(a,b) such that, for every
n>=h and every positive multiple m of M_(a,b),

    #components(Omega_A(n,m)) >= binom(n,h)+1.

Each constructed rigid component has 2^(m-1) words when pair updates, or
their embedding in larger allowed windows, are available. In particular,
m=M_(a,b) ceil(n/M_(a,b))=Theta_(a,b)(n) is compact. This is a lower bound;
no matching general upper bound is established.

### Proof

Use the a-wire gate F exchanging 0^a with 1^a and fixing all other strings.
Every output depends essentially on every input. Cross dependencies follow
by comparing 0^a with unit vectors. For dependence on its own input, hold
the other a-1 bits in a mixed pattern; this uses a>=3.

Arrange fully dependent gates along supports E_1,...,E_k, where successive
supports share one connector and add a-1 fresh wires, with no other
intersections. With rightmost-first products, all a outputs in E_1 depend
on the full union of 1+k(a-1) wires. For i>=2, the a-1 fresh outputs in
E_i depend on precisely U_i=union_{j>=i} E_j. Dependence propagates because
each step combines fresh independent variables with one nonconstant
function on a disjoint suffix.

A single output of a k-gate arity-a circuit depends on at most 1+k(a-1)
inputs: its backward structural cone gains at most a-1 per gate. Equality
forces each scanned gate to have full arity, intersect the current cone
once, and add a-1 fresh wires.

If h_1...h_k is an equal-length alternative, h_1 must include every E_1
output: omitting one leaves too few gates to supply its dependencies. Thus
its support is E_1. Inductively, h_i must include all a-1 fresh outputs
of E_i, or again their dependency counts are impossible. Saturation of the
root cone puts its remaining wire in the preceding support union;
saturation of a fresh output's suffix cone puts its support inside U_i.
The intersection is the unique preceding connector, fixing E_i completely.

Once supports agree, h_1^-1 g_1=(h_2...h_k)(g_2...g_k)^-1 is supported
both on E_1 and U_2, hence on their single shared wire. It is I or NOT.
Cancellation inductively shows all factorizations have precisely the form

    h_i = eta_(i-1) g_i eta_i,
    eta_0=eta_k=I,

where eta_i is I or NOT on connector i. These 2^(k-1) factorizations are
distinct by left-to-right cancellation. Input/output NOT operations
preserve full dependence, so the lemma survives overlapping updates.

Now arrange L supports in a cycle, each using two cycle connectors and
a-2 private wires. The union has h=(a-1)L wires. If V is the resulting
F-gate product and r its finite order, set W=V^(2r) and M_(a,b)=2Lr.
Every window of at most b=L-1 gates is a proper path. Its ordered supports
and full dependence are invariant under all future updates. Global
inter-gate NOT gauges describe the component, with m-1 independent bits;
pair updates toggle them individually, proving its stated size.

Embedding W and its repetitions onto each h-element subset of the n wires
gives binom(n,h) disjoint components. None contains an idle gate, so I^m
supplies one additional component. Finiteness of r suffices because a,b
are fixed. No Spin invariant is needed. For a=3 this recovers and slightly
widens the parameter scope of the existing support-rigidity theorem.

The a=2 version is not proved: the proposed F is complemented SWAP and
does not have full dependence. No conclusion for the full two-wire
alphabet follows from this argument.

## 3. Arbitrary global permutations and other compact libraries

**Proved:** if the alphabet is an entire finite group G including I, the
identity fiber has exactly one component under pair moves for every m.
The replacement (a,b)->(I,ab) successively converts any identity word to
I^m in at most m-1 steps. This covers G=S_(2^n) and G=A_(2^n) when their
entire element sets are primitive alphabets.

This does not supply a compact universal gate model. Uniform sampling from
S_(2^n) requires log_2((2^n)!)=Theta(n2^n) random bits, and generic elements
do not have polynomial-size NCT implementations: the number of polynomial
length NCT descriptions is only exp(poly(n) log n). A restricted compact
alphabet need not contain the product ab or all uniformly chosen a.

**Unresolved:** a useful general exact component count for a specified
polynomial-size alphabet of efficiently implemented all-wire gates.
The exact algebraic object is the degree-m part of the word-monoid
congruence generated by all valid equal-length equations of size at most b.
The analogous group presentation supplies invariants but need not classify
components, because group derivations can use unavailable inverses or
intermediate word lengths. No universal compact-alphabet impossibility is
inferred from the particular local libraries above.

## Boundaries, dependencies, and falsification

- m=0 is one empty-word state. With NCT or pure Toffoli and no I, m=1 is
  infeasible; with I it is a singleton. At m=2 a pair bath refreshes the
  whole nonempty identity fiber. If only {3,4,5} is allowed, m=2 has no
  nontrivial move instead.
- Pure Toffoli on n<3 has no gates. On n=3 its three gates are odd
  permutations, excluding odd identity lengths. Odd identity lengths are
  possible at larger n: d=3 gives the 21-gate controlled-cycle identity.
- At b=d a window can close a data cycle. The frozen/path proof applies
  only to b<d. Arbitrary idle padding, cyclic boundary updates, and changes
  at noncontiguous positions are outside the proved counts.
- Components obstruct global worst-case convergence. They do not prove
  hardness of direct sampling or slow mixing inside an actual component.
- Inputs reconstructed here: the December 10 path-rigidity proof and
  December 11 A3 cone/gauge proof. New deductions: disjoint Toffoli modules,
  compact singleton specialization, and the arbitrary fixed-arity extension.
  No external theorem is needed for these component bounds.
- Exact checks are in check.py/results.json. They include complete NCT
  fibers on disjoint paths of lengths 2,3,4, giving exactly 2,3,6
  interleavings; the original single-path tests; a complete 2048-state A3
  component; and dependency propagation for arities 3..6. Finite checks
  can falsify these arguments but do not replace the proofs.
- A targeted source check of Feng--Li, *A complete set of transformation
  rules for reversible circuits*, arXiv:2508.17273v2, section III-A,
  confirms that its rules include AA=empty and two-to-one replacements,
  and rule 5 has growing length. Its completeness claim is not the fixed
  length, bounded-window assertion considered here:
  https://arxiv.org/html/2508.17273v2 .

The first unresolved step toward an exact answer is a classification of
all remaining components. The above theorems classify only the constructed
families. A general mixing theorem would require both a changed target or
move set and a separate quantitative argument.
