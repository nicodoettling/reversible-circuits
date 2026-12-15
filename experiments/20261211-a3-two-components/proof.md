# Unboundedly many positive-Spin components over the full three-wire alphabet

Date: 2026-12-11. **Status: proved, with correlated internal analytic audits
and exact finite checks. No external or formal certification is claimed.**

The conjecture that Spin is the only component invariant is false for
every fixed window bound. The obstruction is not an isolated circuit:
each constructed component has exactly 2^(m-1) words.

## 1. Model and statement

A_3(n) is the set of all distinct permutations on n bits supported on at
most three wires, including one idle symbol I. Supported on S means that
coordinates outside S are fixed and the action on S depends only on the
input coordinates in S. The target is uniform on the literal ordered
identity words of exactly m gates. Products act rightmost first. No wires
have prescribed values, and no circuit slots are added during a move.

For b>=2 and m>=2 use the half-lazy heat bath: otherwise choose k uniformly
from 2,...,min(b,m), a nonwrapping contiguous window uniformly, and a
uniform equal-length factorization of its current product over A_3(n).
The m=0,1 identity fibers are singleton chains. This kernel is reversible
for the uniform law; the component proof covers every allowed replacement.

**Theorem.** Fix an integer b>=2 and set L=b+1. There is a positive integer
M_b depending only on b such that, for every n>6b and every positive
multiple m of M_b, the positive canonical Spin sector has at least

    binom(n,2b+2) + 1

connected components. Each of the binom(n,2b+2) explicitly constructed
components has exactly 2^(m-1) states. If m also exceeds the known
negative-witness length m_0(n), the full identity graph has at least

    binom(n,2b+2) + 2

components. Therefore neither exactly two components nor any uniform
constant bound on components can hold for fixed-size windows.

Here M_b is explicit: take the three-wire gate swapping 000 and 111,
place it around the length-L support cycle defined below, let r_b be the
order of the resulting permutation on 2L wires, and set M_b=2Lr_b.
Finiteness alone suffices: for fixed b, r_b is a constant independent of n.

Taking m=M_b ceil(3n^2/M_b) gives the obstruction with both Spin signs
present and m=O_b(n^2). Taking m=M_b ceil(N/M_b), N=2^n, gives m=Theta_b(N)
for sufficiently large n. More generally one can choose multiples above
any prescribed polynomial-in-N threshold. This does not assert failure
at every individual integer length; repetition, not idle padding, is used.

## 2. A concrete fully dependent reversible gate

Let g exchange 000 with 111 and fix the other six three-bit inputs. This
is a reversible involution and belongs to A_3(n) on any chosen triple.

Write addition over F_2 and define

    f(a,b,c)=1+a+b+c+ab+ac+bc.

This is the indicator that all three bits are equal. Then

    g(a,b,c)=(a+f,b+f,c+f).

Every output depends essentially on every input. For example, the first
output is 1+b+c+ab+ac+bc, with Boolean derivatives b+c, 1+a+c, 1+a+b.
Each derivative is nonzero as a function. The other outputs follow by
symmetry. The checker verifies this directly from the eight-entry table.

Call a three-wire permutation *fully dependent* when all nine such input
dependencies are essential. Input and output NOT operations preserve this
property. The rigidity lemmas apply to any such gates, including the
different gauge-modified gates reached during the heat bath.

## 3. Dependency cones and path rigidity

**Cone bound.** An output of a circuit with r gates of arity at most three
depends on at most 2r+1 input coordinates.

**Proof.** Trace a structural dependency set backwards from that single
output, scanning gates in order of last application first. If a gate's
support is disjoint from the current set, leave it unchanged. Otherwise
union its support into the set. This adds at most two wires. The true
essential dependency set is contained in the final structural set, proving
the bound. If equality 2r+1 holds, each of the r gates must have a support
of size exactly three, intersect the current set in exactly one wire,
and add exactly two. The final structural set equals the actual dependency
set. This saturation conclusion does not assume full dependence of the
competing gates.

Consider distinct wires

    u_0,v_1,u_1,v_2,u_2,...,v_k,u_k,

and ordered supports E_i={u_(i-1),v_i,u_i}. Put

    U_i = union(E_j : i<=j<=k),     |U_i|=2(k-i+1)+1.

Let g_i be fully dependent on E_i and let P=g_1...g_k. Then the three
outputs in E_1 depend on exactly U_1. For i>=2, the two final outputs
v_i,u_i depend on exactly U_i.

To see this, work backwards from g_k. At each step two fresh variables
are inputs to g_i, together with a function of the disjoint tail inputs
whose image is {0,1}. Essential dependence propagates through that shared
input: for a tail variable, choose the two fresh variables so that the
outer output distinguishes the two values of the shared input; for a
fresh variable, choose a tail input attaining the needed shared value.
There is no possible cancellation due to overlap of the two fresh inputs
with the tail, since those sets are disjoint. Later-applied gates only
alter u_(i-1), not v_i,u_i. This proves the claimed dependency sets.

**Path-rigidity lemma.** Every length-k factorization

    P = h_1 ... h_k,       h_i in A_3(n),

has exactly the ordered supports E_1,...,E_k, even if competing factors
are initially allowed to involve other ambient wires.

**Proof.** Each output in E_1 has 2k+1 essential dependencies. If h_1
omitted that output, only k-1 remaining gates could influence it, violating
the cone bound. Thus h_1 has support E_1.

Saturation of the backwards cone of any one of these outputs forces every
subsequent h_i to meet the union of preceding supports in exactly one
wire and add exactly two. Its final union must be U_1, so outside wires
cannot occur anywhere in the alternative factorization.

Suppose the first i-1 supports have been identified. For i>=2, neither
v_i nor u_i lies in their union. If h_i omitted either coordinate, its
output could be influenced by at most k-i gates, with at most
2(k-i)+1 dependencies. But the required dependency set U_i has size
2(k-i+1)+1. Therefore h_i contains both v_i and u_i.

The saturated cone of a root output in E_1 puts the third support wire of
h_i in the preceding support union. On the other hand, the saturated cone
of output v_i through the suffix h_i,...,h_k has final support exactly
U_i, so every wire of h_i lies in U_i. The preceding support union and U_i
intersect only at u_(i-1). This forces the third wire and proves the
induction. For k=1, equality of the one-gate products is immediate.

**Exact fiber lemma.** In fact every alternative factorization is uniquely
of the form

    h_i = eta_(i-1) g_i eta_i,
    eta_0=eta_k=I,

where eta_i is I or NOT on the shared wire u_i. Thus the complete length-k
factorization fiber has exactly 2^(k-1) words, all fully dependent on the
same ordered supports.

**Proof.** Once supports are fixed,

    h_1^(-1) g_1 = (h_2...h_k)(g_2...g_k)^(-1)

is supported both on E_1 and on U_2, hence on their intersection {u_1}.
The only permutations of one bit are I and NOT. Call this eta_1, so
h_1=g_1 eta_1 and h_2...h_k=eta_1 g_2...g_k. Cancel and repeat to obtain
the formula. Conversely every such formula telescopes to P and stays in
the alphabet. Distinct choices give distinct words: the first gate fixes
eta_1 uniquely, then the second fixes eta_2, and so forth. Finally input
and output complements preserve full essential dependence.

## 4. Identity circuits whose support sequence cannot change

Use 2L wires u_0,...,u_(L-1),v_0,...,v_(L-1), and put the gate g of section 2
on each triple

    E_i = {u_i,v_i,u_(i+1 mod L)},       i=0,...,L-1.

Let V=g_0...g_(L-1), let r_b be its permutation order, and define the literal
word

    W=V^(2r_b),       M_b=|W|=2Lr_b.

This computes identity. In any central double cover with fixed gate lifts,
V^r_b lifts to a central sign, so its repeated square W has sign +1.
In particular W is positive for the canonical Spin convention from
../20261211-a3-connectivity/proof.md. Every repetition W^t is also positive.

Every contiguous window of k<=b=L-1 gates in W^t is a proper path of
the type in section 3: its 2k+1 wires are distinct except for the specified
neighboring intersections. This remains true across period boundaries.
It also holds at k=L-1; the path has 2L-1 wires and does not close.

The path and fiber lemmas show that a heat-bath replacement preserves
the actual support of every gate position and keeps every gate fully
dependent. These are inductively preserved hypotheses, so the same
conclusion applies after arbitrarily many updates. In particular W^t
cannot reach an idle-containing circuit, and cannot reach any circuit
with a different ordered support sequence.

**Exact component.** Let m=|W^t|, and let s_i be the unique shared wire
between positions i and i+1. The entire communicating component is

    h_i = X_(s_(i-1))^epsilon_(i-1) g_i X_(s_i)^epsilon_i,
    epsilon_0=epsilon_m=0,

with independent bits epsilon_1,...,epsilon_(m-1). Endpoint factors with
epsilon=0 mean I; no external wire is needed for them.

Every local replacement changes only internal gauges, by the exact fiber
lemma. Conversely a pair replacement inserts or removes NOT on the shared
wire, changing any selected epsilon_i. Hence all gauge vectors are
reachable. Their action is free by cancellation from the first gate
onwards. The component has precisely 2^(m-1) states. For pair moves its
non-loop graph is a binary hypercube; larger allowed windows add edges
without enlarging the component.

Thus absence of isolated vertices does not imply sector connectivity.
These are explicit large components, classified completely within this
family. No quantitative mixing claim for the global or sector law follows.

## 5. Counting same-spin components and controlling length

For each subset S of 2L wires among the n ambient wires, choose a fixed
ordering of S and embed the same template W^t. Wire relabeling conjugates
the endpoint permutation of V, so its order r_b and the length m are
identical for every choice of S. The union of the positional supports is
S and is invariant throughout the component. Different subsets therefore
give at least binom(n,2L) distinct positive components.

The all-idle circuit I^m belongs to a further positive component. For
n>6b, Spin is invariant throughout the full graph by the prior theorem.
If m>=m_0(n), its explicit negative witness padded by idles supplies a
further component, disjoint from all these positive components.

Because b is fixed, M_b is a constant independent of n. Repeating W rather
than adding idles retains the rigid pattern at all multiples of M_b.
The parameter choices stated in section 1 give polynomial-length bad
families. The finite permutation-order bound r_b<=(2^(2L))! suffices for
this fixed-b statement; no asymptotic mixing or order estimate is assumed.

**Growing-window limitation.** The same rigid-cycle construction exists
when b grows and 2(b+1)<=n, but r_b is then no longer a constant. This
investigation does not prove a polynomial-in-N bound on M_b for arbitrary
b=c log n. The constant-window conjecture is refuted; that additional
length-restricted logarithmic-window question remains unresolved here.

## 6. Exact examples and boundary checks

For the three-gate cycle L=3, exact enumeration on six wires gives
ord(V)=12. Therefore M_2=72. At n=13,b=2,m=288, four repetitions give

    binom(13,6)=1716

distinct rigid positive components, each with 2^287 states. I^288 gives
another positive component. The earlier negative word of length 224,
padded with 64 idles, gives another component because 13>12. Thus the
full graph has at least 1718 components at these parameters.

A smaller complete finite audit uses A on {0,1,2} and B on {2,3,4}, each
swapping its local 000 and 111. Their product has order six. The length-12
identity word (AB)^6 has a complete pair-heat-bath component of 2048=2^11
states. Every state has the original ordered supports and none contains
an idle. Its canonical positive Spin is asserted after embedding into
n>=6 (the word then omits a wire), not from a five-wire lift convention.

The complete pair-fiber checker enumerates every local permutation on
every wire triple, including duplicate descriptions of smaller gates;
accepted global pairs are deduplicated. All eight endpoints arising from
the two orientations and outer NOT gauges on five wires have exactly two
factorizations. A six-wire check also includes proposals introducing a
wire outside the endpoint and again finds exactly the two predicted
factorizations. The analytic cone proof covers arbitrary ambient n.

- m=0,1 are singleton fibers; m=2 connects directly by (g,g^(-1))->(I,I).
  The obstruction makes no claim at these boundary lengths.
- Odd m are feasible because I is present. Our counterexamples use even
  multiples of M_b, which suffice to refute an all-length component bound.
- n<=3 gives the full global symmetric-group alphabet and pair connectivity.
  Our theorem assumes n>6b>=12 and does not concern those cases.
- A window of size L may close the support cycle. The path-rigidity proof
  does not apply there. The construction deliberately chooses L=b+1.
- The theorem concerns exact-length replacements in the elementary A_3
  alphabet. Inserting slots or treating a longer circuit as one gate is a
  different graph. An abstract complete presentation allowing intermediate
  length growth would not invalidate the fixed-length obstruction.

## 7. Dependencies and evidence scope

The rigidity and component proofs are self-contained Boolean-dependency
and permutation arguments. Canonical Spin and the explicit short negative
witness use the preceding internally audited proof. The previous
no-isolated-state theorem remains valid and is not contradicted.

Fingerprint of ../20261211-a3-connectivity/proof.md:
eb4e582ee09fb0107926ad503f3ad13a71cb639d1447022888f71c83a8b72365

Fingerprint of its results.json:
9cac6c7928143e64e8ecc314fc48d97e81e114eb220fc917e94ae12e8182873e

The main same-spin disconnection does not need the negative-witness bound:
squaring identity words supplies positive lift in any fixed central cover.
The canonical convention and n>6b make comparison to the prior sectors
explicit. The numerical 1718 bound additionally uses the recorded finite
order 12 and the earlier 224-gate negative construction.

Exact script and output: check.py and results.json. Full component
enumeration is only claimed for the stated five-wire, length-12 case.
Asymptotic lower bounds follow from the proof, not extrapolation.

All three analytic workers audited the critical cone-saturation step;
their tools were unavailable, so their reports were transcribed and the
coordinator executed the finite checks. These are correlated internal
reviews. Existing files and project-map baselines are preserved; catalogue
integration remains pending.
