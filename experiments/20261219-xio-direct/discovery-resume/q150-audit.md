# Q150 audit: exact exit and capacity accounting

21 December 2026 at 146675c with the experiment delta.
[Q150](../branch-capacity.md) SHA-256
f1413279f8f4306c7336044c8ac5b54382eb5d6c1a34d769d488c4c96c17f65d.
**Keep the main story. No blocking error found.** Single-reader
independent proof check, not certification of unrestricted success.
Use [December B](../plan.md), positive n-wire NOT/CNOT/Toffoli,
distinct wires, rightmost gate first, N=2^n, any fixed polynomial
size bound s. T=max(1,s(n)) integer slots, a letters including
blank in execution order, matrix rows indexed by inputs. Fix
0<eta<=1/16 rational and W=2^floor((1/2-eta)n).

## What the real-valued test decides

Fix a cell and **one** admissible w. On the positive support put
q_d=vec(Q_d) and y=vec(P). A solution of

    sum_d a_d q_d = y

automatically has sum a_d=1 by a complete matrix row. The
condition m_w>0 is precisely existence of such a solution on
this support. In one direction the minimizing Z is orthogonal
to every residual and to 1-Z, so a_d=w(d)Z(d)/m_w works.
In the other direction every interpolant satisfies sum a_d Z(d)=1;
if m_w=0 this is impossible. In fact

    min sum_(w>0) a_d^2/w(d) = 1/m_w,

by Cauchy-Schwarz, with equality at the displayed a. Thus
M_w<=W^2 m_w tests exactly that the **normalized quadratic**
price is at most W^2. It implies absolute price <=W. It is
not necessary for a low absolute price: a cell consisting of
one true and one distinct false endpoint with weights 1 and
2W^2 has m_w=1, price one and fails the ratio at this w.
The compulsory constant pilot may of course do better.

Use the unrounded m_w>0 **and the matching M_w** for some w,
not H, not a minimum M divided by an unrelated m, and not a
test only on the minimizing pilot. Extra inherited vanishing
residuals in the fit preserve the two orthogonality identities
when the image residuals remain; the iff above concerns the
original image-only test. For zero support there is no exit.

**Boundary example.** For n>=2 let A toggle wire 2 when wire
1 is one, B when it is zero (NOT conjugation), and C=AB be
the unconditional toggle. Take P=I and a cell of exactly these
three padded strings, T>=3, constant pilot. Such a finite cell
and its complement have small deterministic recognizers.
The supports of A,B are disjoint, so I=A+B-C as matrices.
The coefficients are forced by the fixed entries on the
two half spaces and their sum. Hence M=3, m=1/3, H=0, no
true word, and a signed exit for W>=3 **including equality**.
The parent universe contains the all-blank solution. This
shows concretely why to test before flooring or pruning.

The Q148 prefix elimination works with rational signed
intermediate matrices: carry the entire tensor vectors for
the terminal moments under the uniform letter extension.
Their terminal feature includes the cell predicate. Only
the final w times the predicate must be nonnegative for the
absolute bound. Preserve the constant, both weighted orders
and the mixed image entries. Dependences from minors of
actual prefixes add polynomial bit lengths to the common
denominator. Normalizing the retained true signed sum gives
the same price bound; individual terms need not all be true.

## Tree accounting

* The unrounded lower bound counts actual descriptions, not
  distinct endpoints. The parent optimizer remains feasible
  in every child. Sum the child upper estimates using that
  **same** optimizer before switching pilots. This proves
  (150.1); the unrestricted minimum need not be additive.
* The known divisibility condition on actual counts is
  necessary for the rounded lower bound. The child sum is
  a multiple of b_C by divisibility and <=g(C), hence <=H(C).
  Fixed disjoint block endpoints give this divisibility by
  arbitrary substitution within each block. Extra restrictions
  breaking that symmetry require rechecking it or using one.
* On a true route B>0. Its reference transition probabilities
  telescope to H(leaf) R_d/H(root). Terminal homogeneity
  gives exact H there. Count all true strings separately
  but share their rebate within a leaf. This gives (150.2)
  without conditioning on a successful branch. For (150.3)
  discard any zero-pi terms of the positive sum, then apply
  Jensen to R_d/pi_d on the remaining support.
* Searching all nodes of reference mass >=1/J costs at most
  J per depth plus tested children. This requires a heavy
  **cell**, not merely high total success mass. The other
  deterministic shortcut counts all positive descendants
  of an H<=J node by integer subadditivity at each level.
  Both arguments use the chosen tree, not the union of
  all partitions tried for selection.
* For the general-tree wording keep the explicit operational
  hypotheses: terminal cells are homogeneous with a public
  way to retrieve a representative, and cell predicates,
  menus, trials and all exact contractions have bounded
  polynomial cost. A polynomial branching/depth bound alone
  does not give a recognizer. These conditions hold for the
  explicit slot and block constructions. For a general
  matrix-product indicator one may find a member of a
  nonempty cell by fixing letters with positive completion
  count. At fixed s the number of proposed position subsets
  and assignments is 2^O_s(n). Final stage rejection error
  is <=2^(-n^2) per draw, still negligible over polynomial
  depth and repetitions. The reference law is ideal; actual
  early exits only improve it apart from this charge.

Given a sufficient success bound, use [Q142](../frequency-transport.md)
at T<=N^(eta/4) eventually, or pad a verified word, with the
stated common length, public maximum at n>=2 and n=0,1 exceptions.
The public tree, tie choices and tape couple the full results
on success. Padded-source failures require their own probability
charge even though exact. No such general bound is proved.

## Reproduction

Python 3.14.4, standard library, deterministic:

    python3 -B experiments/20261219-xio-direct/check_branch_capacity.py

[Script](../check_branch_capacity.py), SHA-256
526256f6cb56f42c31c397e583af7b12f363e0359e3eb47e117efce8ffa4dc4f,
reproduced [the counts](../branch-capacity-results.json)
byte for byte. All six layouts/menus used 24 targets and
625 witness descriptions each. The single-slot flat case
gave 15 false positive children after flooring, 10 incomplete
targets and minimum 6/11; the other five had minimum one.
This tests the reference accounting, not the signed exit.
