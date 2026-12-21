# Remove intermediate color tables and refit across scales

21 December 2026 on 146675c with the direct drafts.
[Color flows](color-flow.md), [checkpoint](color-flow-checkpoint.md),
[Q186](../uniform-word.md), [contract](../plan.md).
**Exact elimination identity and polynomial multiscale search.
No guarantee that pruning keeps a genuine solution.**

Use the conventions and either the single color or the joint
sign bank of the color-flow note. The endpoints have norm one.
Over a chronological graph of literal word fragments write
w_e for the mass on e, a_e for its conditional precolor, P_e
for forward transport. All averages are with respect to the
flow. At vertex v the incoming mean after transport equals
the outgoing mean before transport, both c_v. The price is

    D = sum_e w_e ||a_e - c_parent||^2.

Arbitrary real colors are legal **for planning**; (2) there
needs neither the box constraints nor a true path coupling.
Rounding uses only the probabilities and the literal words.

## 1. Eliminate a cut at no price

For every incoming edge e of v and outgoing edge j create a
direct edge across v labeled by P_j P_e and carrying

    w_ej = w_e w_j / w_v,
    a_ej = a_e + P_e^*(a_j - c_v).                            (J1)

Skip zero masses. The average over j for a fixed e is a_e.
For fixed j the average postcolor over e is

    P_j (mean_e P_e a_e + a_j - c_v) = P_j a_j.

Thus (11) in the color-flow note is unchanged at both
surviving cuts. Expand the price of the new edges:

    sum_ej w_ej ||a_ej - c_parent(e)||^2
      = sum_e w_e ||a_e - c_parent(e)||^2
        + sum_j w_j ||a_j - c_v||^2.

The cross term vanishes by averaging over j first, and
P_e is an isometry. This is why merely copying a_e onto
the concatenation would not work. The correction need
not be a possible coloring of a true prefix.

Conversely a direct edge with precolor a can always be
factored into e,j by giving it its own intermediate mode
of color P_e a. This adds zero to the cost. Consequently
if all factorizations through unrestricted intermediate
modes are permitted, their least price is exactly that
of the convex problem on the full list of two-fragment
products. This conclusion is for unrestricted planning
colors; the forward cap below suffices for the algorithm.

For a complete path with no pruning, the transported
deviations in (J1) are martingale differences when pulled
back to the start, because the next deviation has mean
zero given the path so far. The final direct-edge law has

    E a_path=f,    E P_path a_path=g,
    E ||a_path-f||^2=D.

Thus no unknown intermediate state variables at all are
necessary **if** one can afford all the direct edges. In
this form (2) follows just by centering P_path^* g and
applying Cauchy-Schwarz. This does not make the number of
direct edges polynomial.

## 2. A bounded table algorithm

Start with the union of public modes described in Section 6
of the color-flow note, or any feasible program graph of
that type. Use the fixed slot budget of that note. Further
include **all** off/on fragments of a consecutive block
of at most n elementary layers as initial options, if
desired. One can first remove the hidden internal cuts of
each block by (J1), without listing paths through the
old modes: every composite is already an allowed word
between any two surviving modes. Identical edges can be
averaged without increasing the cost. With at most n
layers the new coordinate cap 2n+1 suffices by adding
successive centered bounded colors in (J1). The paths in
this paragraph are only used to prove existence, not
enumerated by mode sequences.

At each scale:

1. Optimize (11)-(12) to additive eta, with
   |b_e(y)|<=R w_e, b_e=w_e a_e. Start with R=1
   for elementary layers or R=2n+1 for the block option.
   The surviving node tables are still bounded by one.
   Derandomize and try the actual word; always retain
   the best observed score.
2. Prune each interface separately. On its positive
   edges freeze a_e. Keep exactly the current vertex
   masses at both ends and their unnormalized color
   tables, i.e. (11) on this interface. Minimize the
   linear price in the remaining edge weights, using
   a basic optimum. With M real coordinates per color
   table and V,V' vertices at the ends, at most
   (M+1)(V+V') edges remain: otherwise a dependence
   in the constraint columns would allow motion both
   ways at a supposed vertex. The original weights
   are feasible. Use rational squared norms and public
   ties. Optional other edges can be kept for the
   trial words in the next step.
3. Join adjacent pairs of interfaces. Include all
   ordered concatenations of surviving word labels
   in their chronological order. Permit them between
   any surviving endpoint modes of the two outer
   layers, **even across different old middle modes**.
   An unused last interface can be carried as is.
   Replace R by 2R+1. Repeat from step 1 with fresh
   free weights and precolors, until only one interface
   remains. Also score the individual final labels.

Refitting has a feasible point of price at most the previous
pruned price by (J1). The cap is sufficient by the coordinate
triangle inequality. The new optimization need not store
any of the old numerical weights. In particular repeated
solves avoid uncontrolled growth of precision: the only
new data permanently kept across scales are words, the
original node tables and the cap. Pruning itself is one
ordinary rational LP per interface with polynomial-size
inputs. For the cap R replace the numerator bound in the
smoothing argument by (R+1)^2 w_e^2. The number of
scales is <=ceil(log2(T+1))+1, and R is poly(N) by
the recurrence. Taking eta=p/(64(ceil(log2(T+1))+1))
loses at most p/64 in total. The number of retained
labels per interface is polynomial with an exponent
**independent of the scale**, so squaring it for a
single trial list and multiplying by the fixed numbers
of outer vertices remains polynomial. The original
layer budget, not the number of trial concatenations,
is charged to a printed word. No actual output includes
planning weights or intermediate tables.

For example a common zero-cost path that uses missing
middle colors becomes available when the appropriate
two-fragment words first coexist across an eliminated
cut, even when they came from disjoint mode families.
More precisely, if the surviving cuts admit a path
of the proposed fragments mapping their successive
colors exactly, assigning unit weight to it has price
zero and the search attains correlation 1-O(eta) at
that scale. No test on the unreported intermediate
colors is needed. A claim that such a path **will**
coexist is not part of this implication.

## 3. What is and is not preserved

In the unrestricted benchmark the genuine U supplies a
direct edge of price zero. The actual algorithm preserves
the current *fractional price* at each removal up to the
declared tolerance. It need not preserve an unobserved
zero that would become available only much later. In
particular pruning with an LP on an early cut does not
give the minimum over all recursively concatenated words.
The outstanding problem is to establish a subunit price
with the Q186 margin before those choices are lost, or
derive a direct weak word from their products. No extra
assumption on the short shears, adversarial subsets or
rival labels is made. As in the main note, only a score
bound on the actual random full-row parity law would
give unrestricted comparison B.
