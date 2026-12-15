# Kassabov alphabets do not repair constant-window identity-word connectivity

Verdict: **keep**, as a proved obstruction to this proposed repair in sufficiently
long polynomial-in-N regimes. The length m=Theta(N) regime remains unresolved.

This is an analytic worker report. There was no numerical run. The coordinator
originated the cross-group invariant route in Section 3; this worker audited
it and supplied the finite-table uniformization and spectral details. These
are correlated internal mathematical checks, not external certification.

## 1. Target and primary-source dependency

Let N >= 5 and G_N=A_N. Let S_N=(s_{N,0},...,s_{N,d_N-1}) be an ordered list
of distinct group elements, closed under inverses, containing s_{N,0}=1, and
generating G_N. Suppose d_N <= d, with d independent of N. The target is
uniform on literal words S_N^m with product 1, using rightmost-first products.
For fixed b>=2, the graph contains every same-product replacement of a
nonwrapping contiguous window of k slots, for 2<=k<=min(b,m). The half-lazy
uniform-window exact heat bath is reversible for that target. The following
claims concern the whole graph, so changing positive probabilities among these
moves cannot evade them.

**Verified literature input.** Kassabov, *Symmetric Groups and Expander
Graphs*, https://arxiv.org/pdf/math/0505624, Theorem 2 (PDF page 2) constructs
bounded-cardinality generating sets for A_N with a positive expansion constant
independent of N. Theorem 3 (PDF page 3) gives the S_N counterpart. Symmetrizing
and adjoining identity preserve bounded cardinality and a positive uniform
expansion bound. Consequently the endpoint walk has a constant spectral gap
after a harmless fixed laziness adjustment and diameter D_N=O(log|A_N|)
=O(N log N). Those are endpoint statements, not local identity-word connectivity
or mixing statements. The proof below needs only the diameter conclusion.

**Implementation caveat, proved.** A constant number d of primitive gates,
each acting on at most three wires, collectively touch at most 3d wires and
cannot generate A_(2^n) when n>3d. More generally, if all d abstract generators
have implementations of at most t three-wire gates, universality requires
3dt>=n. Thus at least one generator in a bounded-cardinality universal library
requires Omega(n) three-wire gates. Kassabov's group-theoretic theorem does not
identify each global generator with one Toffoli gate. Compilation also changes
the literal fixed-length word law.

## 2. Short-relation lift obstruction

For a fixed ordered alphabet cardinality q<=d, its b-table consists of the
truth values of

    eval_N(u)=eval_N(v),  |u|=|v|=k, 2<=k<=b,

for all literal index words u,v. There are finitely many possible tables,
depending only on d,b. Define H_N to be the group on symbols x_0,...,x_(q-1)
with x_0=1 and every equality in that table as a defining relation. There is
a surjection H_N -> G_N. The table contains x_i x_j=x_0^2 whenever s_j=s_i^-1,
so the marked alphabet in H_N is symmetric.

Every permitted block replacement preserves the H_N-valued product. If H_N is
infinite, the kernel of H_N -> G_N is infinite. Every kernel element has a
positive-symbol representative, and identity padding raises its length to any
larger integer. Thus the number of components is unbounded as m increases.

For fixed d,b only finitely many H_N presentations occur. Let C(d,b) be the
maximum order among the finite groups in this finite collection, or zero when
none is finite. If |G_N|>C(d,b), H_N must be infinite. This establishes an
all-length obstruction without any expansion hypothesis.

For a fixed such N, the largest component's uniform target mass tends to zero
as m tends to infinity. Indeed a component is contained in one lift value h.
Its mass is at most

    p_H^m(1,h) / p_G^m(1,1).

The denominator tends to 1/|G_N|. On the infinite connected group H_N, the
symmetric walk with positive identity mass has sup_h p_H^m(1,h)->0. One proof
uses the spectral theorem on l2(H_N): its self-adjoint transition operator has
no nonzero l2 eigenfunction of eigenvalue 1, and identity mass excludes -1;
therefore P^m delta_1 tends to zero in l2. This statement supplies no uniform
bound on the required length.

## 3. Finite cross-group invariant with polynomial-length control

**Theorem, proved.** Assume additionally D_N<=a N log N, uniformly in N. For
every fixed b>=2 and epsilon>0, there are constants C_epsilon,N_epsilon such
that for all N>=N_epsilon and all

    m >= C_epsilon (N log N)^3,

every connected component of the stated heat-bath graph has uniform target
mass at most epsilon. Constants may depend on d,b,a,epsilon and the family of
ordered alphabets. In particular at m=ceil(N^4), the maximal component mass
tends to zero. The same holds along the circuit subsequence N=2^n.

### A. Identical short tables give a component invariant

Choose distinct N,M>=5 whose ordered alphabets have the same size q and the
same b-table. Evaluate a literal index word w in A_M using the matched labels.
Every allowed replacement in A_N is an equality listed in the common table,
so this A_M evaluation is invariant throughout its heat-bath component.

Let Q be the subgroup of A_N x A_M generated by the joint marked generators

    (s_(N,i),s_(M,i)), 0<=i<q.

Both projections are onto. A_N and A_M are nonisomorphic finite simple groups
because N!=M and both are at least 5. A subdirect product of two nonisomorphic
simple groups is their direct product: projection-kernel normal subgroups
either yield both full factors, or give an isomorphism between the factors.
Thus Q=A_N x A_M. The joint alphabet is symmetric because the inverse-pair
equalities are among the common length-two table entries, and it contains
identity. Its entries are distinct because their first coordinates are.

### B. Joint diameter

Write D=D_N and K=|A_M|. Choose a representative word t_g of length at most D
for each g in A_N, with t_1 empty, and regard it as an element of Q. Schreier
generators t_g s_i t_(g s_i)^(-1) generate the kernel of Q->A_N, each with joint
word length at most 2D+1. The kernel is A_M. A connected Cayley graph on K
vertices has diameter at most K-1, even if its generating set is large.
Therefore every joint group element has word length at most

    Delta = D + (K-1)(2D+1).

This uses existence of representative words, not an algorithm to find them.

### C. Elementary spectral bound and conditional mass

For any finite group Q with a symmetric q-symbol alphabet and word diameter
at most Delta, translated canonical paths imply

    gap(P) >= 1/(q Delta^2).

For completeness choose, for every z in Q, one word of length at most Delta.
Route the pair (x,xz) by its left translate. Telescoping and Cauchy-Schwarz
bound Var(f) by q Delta^2 times the Dirichlet form: each difference word uses
at most Delta symbols, and translation makes each occurrence use every edge
of the indicated generator equally often. This is solely an endpoint walk
estimate, with no identity-bridge inference at this step.

The identity symbol has mass 1/q, so every eigenvalue is at least -1+2/q.
Consequently the absolute nontrivial spectral radius is at most
1-1/(q Delta^2), and

    | |Q| p_Q^m(x,y) - 1 |
       <= |Q| exp[-m/(q Delta^2)].

At

    m >= q Delta^2 log(3|A_N||A_M|),

the relative error is at most 1/3. Under the uniform word law conditioned on
A_N product 1, the probability of any fixed A_M product h is at most

    [(4/3)/(|A_N|K)] / [(2/3)/|A_N|] = 2/K.

Every heat-bath component is contained in such an event. Since M is fixed and
D=O(N log N), the displayed mixing length is O_M((N log N)^3).

### D. From a subsequence to all sufficiently large N

Only finitely many alphabet-cardinality/table types exist. Discard those
occurring at only finitely many N; their combined occurrence set is finite.
For each remaining type T choose one fixed index M_T with
|A_(M_T)|>=2/epsilon. Such a choice exists because T recurs for unbounded N.
For all sufficiently large N, its type is recurrent and N differs from every
chosen M_T. Apply A-C with that fixed partner. Taking the maximum over finitely
many constants gives C_epsilon and the asserted uniform result.

For m=ceil(N^4), eventually N^4>=C_epsilon(N log N)^3 for every fixed epsilon.
Hence the maximum component mass tends to zero. Any fixed number of components
also carries vanishing total target mass by using epsilon divided by that
number.

### E. Symmetric groups

The same conclusion holds for uniformly bounded symmetric identity-containing
generating sets of S_N with diameter O(N log N). For distinct N,M>=5, a
subdirect subgroup J of S_N x S_M has common quotient either trivial or C2:
the only proper nontrivial normal subgroup of either factor is its alternating
subgroup, and the full symmetric groups have distinct orders. Thus J is either
the whole product or the subgroup of pairs with equal sign. Its kernel over
S_N is S_M or A_M, of order K>=|A_M|. The Schreier estimate is unchanged with
this kernel, and joint endpoint mixing bounds each conditional invariant mass
by 2/K. Repeating the finite-table argument proves the same vanishing mass at
m=ceil(N^4). This conclusion uses the elementary normal-subgroup classification
of S_N for N>=5; it does not rely on an assertion of independence between signs.

## 4. Boundaries, limitations, and falsification checks

- N,M>=5 and N!=M are essential for the simple-group product argument. The
  small isomorphism coincidences among alternating groups are avoided.
- The ordered alphabet must be symmetric and contain identity. Both can be
  enforced for Kassabov sets with a constant enlargement. Identity permits
  every sufficiently large integer length; no parity restriction remains.
- b>=2 ensures inverse matching in the joint alphabet. With b=1 the graph on
  distinct symbols has no nontrivial moves, so connectivity already fails.
- m=0 and m=1 give singleton identity-word spaces, outside the lower bound on
  m. The theorem makes no claim for small m, including m=2.
- No assertion is made for growing b. The finite-table constants can then
  depend on N, invalidating the polynomial-length conclusion.
- The theorem does not resolve m=Theta(N), nor m=poly(n). It does prove a
  failure at a concrete polynomial length m=N^4 and beyond the stated
  epsilon-dependent threshold.
- The cardinality bound d is essential. Full three-wire libraries have
  cardinality growing with n, so this is a different obstruction from their
  previously proved support rigidity.
- The S_N extension explicitly accounts for its shared sign quotient; see
  Section 3E. A_N already meets the universal reversible computation target.
- Constant endpoint gap has not been used to claim bridge mixing. It was used
  only to bound diameter and then the distribution of a rigorous component
  invariant.

## 5. Claim ledger

| Claim | Status | Assumptions | Evidence | Action |
| --- | --- | --- | --- | --- |
| Kassabov bounded generating sets yield uniform endpoint expansion | proved literature input | A_N or S_N, abstract global generators | Source Theorems 2,3 inspected | Use only endpoint consequence |
| Constant local rewrites preserve the short-presentation lift | proved | Fixed symmetric bounded alphabet, identity, b>=2 | Section 2 | Retain |
| Large finite groups have infinite short lifts at fixed d,b | proved | Unbounded orders | Finite-table argument | Retain; no rate by itself |
| Matching A_N/A_M tables produce an A_M-valued invariant | proved | Distinct N,M>=5 | Section 3A | Retain |
| Maximal component mass tends to zero at m=N^4 | proved | Uniform O(N log N) base diameter, fixed d,b | Sections 3B-D | Coordinator audit before promotion |
| Near-total component exists at m=Theta(N) | unresolved | Same model | No bound at that scale | Leave open |
| Each Kassabov primitive is constant-cost Toffoli-equivalent | refuted | Constant total library cardinality as n grows | Wire-support union bound | Keep compilation distinction |

First unproved positive step: a specified alternative gate alphabet and move
set must supply an invariant-eliminating path construction at fixed m, or a
proof that one invariant fiber captures 1-o(1) mass in a stated length regime.
Endpoint expansion alone cannot supply either claim.
