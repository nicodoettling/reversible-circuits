# Q88. Changing one input of a batched linear mask

20 December 2026. **Conditional comparison proved at author
scope; partial construction, not a Boolean reader.** [December
B](plan.md), N=2^n, complete records, nonuniform poly(N)
observations. This returns to the arithmetic of [Q1](quotient.md)
rather than assuming any of Q83-Q87's missing publications.
It gives both the subtable **bit count** and a negligible joint
comparison for a different output type. It does not give the
scalar specification. The group operations below only form
encodings, and require no pairings.

The central change is to put one linear mask **across the rows**
rather than treat the rows as independent users of a common key.
The mask's coefficients are encoded in a group. A comparison can
then single out any selected row, even though no direction used
by the actual sampler is dedicated to it. This is possible
despite also giving out a plaintext correction on the private
inputs. Section 3 accounts for that correction.

## 1. Quantifiers and independent inputs

Use a publicly generated cyclic group of prime order p, generator
g, canonical representations and [a]=g^a entrywise. Work modulo
p unless a lift is specified. The public parameter string,
group operations and element lengths have bounded poly(n) cost.
To price one explicit version let log2 p be poly(n), >=16 n^2.
As in Q62, the security scaling at this representation size is
explicit, not inferred from security against just poly(n) tests.

* Use the ordinary DDH term of [Q62 Section 1](grid-translation.md),
  called eta, for this group family.
* Use the independent G-short exponent indistinguishability
  (G-SEI) term: a single [u] for u uniform in [0,2^(2 n^2))
  versus [u] for u uniform modulo p, with the same public
  group data. Write its gap sigma. This uses the distribution
  in [Concretely-Efficient Multi-Key Homomorphic Secret Sharing
  and Applications, Definition 2, PDF p. 13](
  https://opencryptology.org/2025/1803/versions/20260428T172000Z.pdf#page=13)
  at security parameter lambda=n^2. The paper's [m] denotes
  {0,...,m-1}. In our prime-order group, raising g to a uniform
  residue modulo p gives precisely a uniform group element.
  The observer sees the generator and the resulting group
  element, **not** the exponent. The comparison is computational,
  not statistical: the short law is uniform on a subset of size
  L=2^(2 n^2), hence its total variation distance from the full
  law is 1-L/p. The interval bounds the arithmetic error in
  the construction. SEI allows the proof to use full exponents
  before the separate DDH step. We do not derive SEI from DDH.

The conditional claim takes both gaps negligible in N at each
enlarged nonuniform poly(N) size, **in the same group family**.
In terms of lambda, the size requirement is 2^O(sqrt(lambda))
for every fixed constant in the exponent, and the gap must be
2^(-omega(sqrt(lambda))). Neither requirement follows merely
from the definition with polynomial sizes and negligible gap in
lambda. No instantiation or security assessment is claimed. One may use
the finite inequality in Section 4 without assuming either rate.
No theorem on a cryptographic construction from the cited paper
is required. In particular we use no auxiliary-input generalization
of a comparison between primitive distributions.

**Relation to point obfuscation.** The DDH-II formulation of
Canetti's DHI-II, as recalled in [The Distinction Between Fixed
and Random Generators, Section 1.3, p. 9](
https://iacr.org/archive/crypto2019/116940274/116940274.pdf#page=9),
keeps both input powers. In the corresponding point obfuscator
the public pair is (h,h^x) for a random base h.

**General source lemma (user's rerandomization argument).**
Fix the same group and generator distribution throughout. Let
X have *any* law with comparison gap at most epsilon between
(g,[X]) and (g,U), with U uniform in the group. Include the
same public metadata in the comparison. Let r,z be independent
uniform residues, fresh even given X. Then the following
successive laws have costs epsilon, eta, epsilon:

    (g,[X],[r],[X r])
    (g, U, [r], U^r )
    (g, U, [r], [z] )
    (g,[X],[r], [z] ).

Indeed in the first transition draw r and raise the supplied
element to that known power. The second is ordinary DDH. For
the last, independently draw both remaining elements and apply
the first marginal comparison in reverse. No sample of the
numerical X is needed by these reductions. There is no entropy
parameter in this proof: one needs the stated comparison for
the chosen source, not a min-entropy bound alone. It does not
imply security with other information about X unless covered
by the premise and the middle comparison.

If [X] is omitted from the output, the first transition alone
gives ([r],U^r). For nonzero r this second element is uniform
conditional on r in the prime-order group. Thus comparison to
([r],[z]) costs at most epsilon+1/p, or just epsilon if r is
sampled uniformly nonzero on both sides. This distributional
claim is not a full point-obfuscator security theorem.

**Batch refinement.** For m fresh bases with [X] retained the
same proof uses the first and last transitions once each for
the whole vector. In fact only **one** ordinary DDH term is
needed in between, at the enlarged test size. From a supplied
triple U=[a], V=[b], W=[c], sample m independent pairs of
uniform scalars s_i,t_i. Give U and the m pairs

    (V^s_i g^t_i, W^s_i U^t_i).

On the real side r_i=b s_i+t_i are independent uniform even
given a,b, and the second exponents are a r_i. On the other
side, conditional on a,b,c with c!=a b, the scalar map

    (s,t) -> (b s+t, c s+a t)

has determinant a b-c, so every pair is independent uniform.
The exceptional event has probability 1/p and gives the real
law. For fixed p the source-to-product comparison therefore
costs at most

    2 epsilon + eta/(1-1/p).

For random metadata and only an averaged DDH comparison use
2 epsilon + eta + 1/p_min, p_min a common lower bound. This
last form avoids conditioning the DDH premise on a particular
setup. Add the field-sampling charges of Section 4 for bounded
draws. The view here does not disclose s_i,t_i or the numerical
r_i. Multiple independent X draws are a different experiment.

**Matrix consequence.** To replace a k by m array [x_i y_j]
on independent uniform field vectors by independent uniform
elements, even retaining [x] and [y], telescope over rows.
For one row the batch construction supplies its base [x_i],
all [y_j], and the products in that row. The other unmodified
rows use independent known x values with the supplied [y_j];
changed rows are independent uniform. Transposing if useful
costs min(k,m) (eta + 1/p_min) in the averaged convention.
The result applies before any fixed efficient postprocessing
using only those encodings and independently generated context.
For instance in [the correlated-field variant](
review-q9-q11/cancel-fields.md) Section 4 the k I eta term for
the rank-one change can use this bound: W there is known for
that change and F does not require the scalar factors of M.
The proof that follows it is separate. This does not reduce
the k I scalar comparisons or supply a Boolean output.

For the interval here take epsilon=sigma. If the second
exponent is short too, switch and restore it separately with
the other scalar known, at cost 4 sigma + eta in all for one
product. Neither a universal entropic assumption nor a point
obfuscator is needed. In [Q89 Section 3](two-column-shift.md)
it is cheaper to reverse the changes from a *common* full-width
middle law.

Fix I,J,d>=1 of size poly(N) and a public matrix A of shape
J by d. Let X have size d by I. Each column represents one
input row in the scalar application. Compare X and

    X' = X + delta e_i^T,       ||A delta||_infty <= B,

for any i and d-vector delta, meaning there are individual
integer lifts of magnitude <=B. Take B<=2^(2 n^2) for the
example. The observer may receive A, X, X', i and delta.
These can have **any** joint law generated given public group
data before sampling the fresh fields below, including other
context generated in bounded poly(N) work, not depending on
a primitive challenge value. A fixed nonuniform description or
fixed public rule is allowed. All proof tolerances are uniform
in these choices. Neither i nor delta is needed by the sampler.

## 2. Algorithm

Set L=2^(2 n^2), W=2^(5 n^2), H=2^(6 n^2),
m=d ceil(log2 p)+4n^2, l=m+2. Independently draw:

* S uniform of shape d by l over the field;
* E of shape J by l with entries uniform on [-H/2,H/2);
* V of shape l by I. The first two rows Z are uniform
  independent entries in [0,L). Remaining rows F are uniform
  independent entries in [0,W).

Integers in boxes are sampled separately. Publish only

    K=A S + E,            Y=X-S V,             [V] .             (88.1)

K,Y are plaintext, including every coefficient. Use a single
public format and no distinguishing flags. This fits

    O((J l + d I + I l) poly(n)) bits

apart from A, which also costs J d times poly(n). In
particular d=2^o(n), I,J=2^Theta(n) give exponential
saving from I J. Given an address j,i compute

    [ (A Y)_(j,i) ] product_b [V_(b,i)] ^ K_(j,b)
       = [ (A X)_(j,i) + (E V)_(j,i) ].                          (88.2)

The perturbation has an integer lift bounded by l H W on
**all** tapes. This is exponentially small relative to p.
This last assertion concerns lifts, not any metric on group
representations. We count the work to produce (88.1) and
compute (88.2) as ordinary bounded poly(N) work. We do not
count a generic group computation as one five-state instruction.

## 3. A change of tags despite plaintext side data

Take a second law of Z: draw its first row v as before, draw
an independent uniform t in [0,L), and set its second row to

    t v + e_i^T.

No t is published and the sampler need not generate this second
law. In both laws all Z entries have nonnegative lifts <=L^2.

First consider the isolated information [Z]. In the second
law replace t by a uniform field element in the **encoding**
using one G-SEI comparison: given [t] one can form the second
row using the known v. Next replace the I entries of v one
at a time by uniform field elements, using [v_j] and the known
fresh full t to form both rows. Now replace the I products
[t v_j] one at a time by independent uniform elements. For
each ordinary DDH embedding use its first base [t] for all
unreplaced positions with newly sampled exponents, the
other base for position j of the first row and the third
element at that position of the second, retaining the fixed
factor [1] at i. Erase that factor in the resulting uniform
law. Finally replace both rows by independent short exponents
by 2I applications of G-SEI. The total is

    (1+3 I) sigma + I eta.                                        (88.3)

Equivalently, at the same two full-width rows apply the batch
refinement in Section 1 with m=I and multiply the second entry
of pair i by [1]. This replaces I eta in (88.3) by
eta + 1/p_min, with bounded draw errors charged separately.

None of these replacements can simply be used in (88.1):
the plaintext Y would require the missing exponents.

Instead write S=[S0 | U]. Draw U uniform d by m and an
independent fair bit matrix R of shape m by 2, and use
S0=-U R. For distinct binary columns the difference has a
unit entry, so the images of their difference under random
U are uniform. The mean collision probability of the image
of a uniform binary column given U is at most 2^(-m)+p^(-d).
Subtract p^(-d), apply Cauchy-Schwarz, and telescope the
two independent columns given U. This changes the joint
law of S by TV at most

    tau=sqrt(p^d 2^(-m)) <= 2^(-2n^2).

Only the matrix S is used at this first step. Now replace
F by F+R Z before using V anywhere. Conditional on the
other fields this costs at most 2m I L^2/W in TV by box
translation. The plaintext simplifies to

    Y=X-U F.

The group entries at the bottom are [F+R Z], computable
from F,R and [Z]. All of K can be computed without Z.
Thus the **same** postprocessing of the isolated comparison
(88.3) gives the two modified full records. Undo the
translation and return S to uniform in reverse order.
For either input matrix the cost of the tag change is at most

    b_tag=(1+3 I) sigma + I eta + 2 tau + 4m I L^2/W.             (88.4)

This treatment of both tag rows is essential to this proof.
There is no independence assertion after conditioning on
the actual plaintext Y.

## 4. Selected change and scope

In the second law let h=(-t,1,0,...,0)^T of length l.
Then h^T V=e_i^T. Couple

    X -> X',   S -> S+delta h^T,   E -> E-(A delta) h^T.

This leaves both plaintext arrays **identical**, and V is
unchanged. Conditional on the tags and t, S remains uniform.
The changed E costs at most J B (1+L)/H by translation.
For general parameters the total gap is therefore bounded by

    2 b_tag + J B (1+L)/H.                                       (88.5)

The inequality requires H >> J B L. With H=2^(6n^2)
and B<=2^(2n^2), the last term is negligible in N.
So are the statistical terms of (88.4), and the lift
bound in Section 2 leaves a factor at least 2^(5n^2)/l
relative to p. This includes the cost over all J addresses,
not just a one-entry marginal.

Draw uniform field elements by reducing ceil(log2 p)+2n^2
fair bits modulo p; the additional cost in (88.5) is at most
the total poly(N) number of such draws in all experiments
times 2^(-2n^2). Integer box draws are exact. Each reduction
uses the supplied elementary sample only by the public
operations indicated above, with newly generated context.
Their size includes the original test, all auxiliary generation,
the full records and the bounded bit-work simulation. The
first and last terms are polynomial in N at any fixed
observer degree. For several changes or independent calls
apply the usual single-record telescopes, generating the
other records from the appropriate known side. Zero shift,
I=1, zero columns of A and degenerate X require no modification.

**What is not proved.** The desired scalar construction
requires an actual bit. In particular a lift near zero or
near half a modulus in (88.2) is not a Boolean instruction,
and no general method of using these records as such is
claimed. A useful next step is a redesigned release with
a directly verifiable group identity or a different public
representation producing the bit by construction. The
prime modulus also differs from the frozen dyadic P11
choice. Section 4 is **not** by itself a substitution in
D12 and does not rely on that proof's excluded implication.
