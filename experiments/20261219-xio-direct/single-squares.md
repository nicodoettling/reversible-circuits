# Q81. One optional point per square, and a shared binary linear map

20 December 2026. **Author proof of a conditional reduction** to
[December B](plan.md). This specializes the application, not
the source class. It removes the product of dot products from
[Q80](quadratic-blocks.md), leaving just **one** multiplication
at each address. The two sides use the same public dictionary
and uniform independent linear coefficients. There is no
secret real-valued approximation and no switch at a large
number of points in any one block.

The construction uses the [forced-coordinate argument](binary-route/selector.md)
Section 1 and ordinary binary LPN. It does not use a local
Boolean generator. The outer ordinary terms are unchanged.
The private publisher in Section 2 remains a construction
task. This is different from [Q10](point-slot.md): there is
one long list of squares, no large-integer arithmetic, and
only an average absolute sign correlation. Q10 has just one
point in the entire call, not one per square.

## 1. Parameters and dictionary

Use Q80's n,h,b,I,J with N=2^n, b=ceil(h/2).
Fix a dyadic 0<d<=1 with d>=1/poly(n). Put

    P = ceil(log2(n+2)),       delta=d^P,
    M = 2^ceil(log2(256 J n^2/delta)),
    S = 2^floor(b/24),         B=S^2,      C=M/B,
    k0 = 2^(2 floor(b/5)),     k = 2^(2 floor(5b/12)).

Use large n throughout. Logarithms of powers up to rounding
are measured in b. Thus M=2^(b+o(n)), C=M^(11/12+o(1)),
k0=M^(2/5+o(1)), k=M^(5/6+o(1)). We have k/4 integral
and delta>=2^(-o(n)). All samples are bounded fair-bit draws.

Use binary arithmetic. Write m=(z,x,y) with z in [C] and
x,y in [S]; call t=(x,y) the offset in [B]. Draw an iid fair
M by k0 matrix A with rows a_m and an independent iid fair
C by 2k matrix G_t **per offset**. Define H with M rows by

    H[m] = (a_m, a_m tensor a_m, 0,...,G_t[z],...,0),

where the last part puts G_t[z] in block t of B. The total
width is

    D=k0+k0^2+2kB=M^(11/12+o(1)).

Use ordinary binary decision comparisons at widths k0, k,
rates k0^(-1/2), k^(-1/2), M and C samples respectively.
Call their gaps eta0, eta1. As in Q8 these are required
negligible in N at all enlarged nonuniform poly(N) sizes;
N is polynomial in either width for the indicated ranges.
No challenge with its secret is ever used.

## 2. A single comparison and a utility test

A mark list E specifies one position of each square or none.
Equivalently use two unit vectors or two zero vectors per
square; E_m=L[z,x] R[z,y]. There is no sum of several such
products. One public column W and H are given. One candidate
answer is

    mu W_m + H[m] u + L[z,x] R[z,y].                              (81.1)

Use private data (mu,u,E); H need not be explicitly expanded.
The literal five-state formula has summed option cost
M^(23/24+o(1)) by the two scans of Q80 and one parity. Both
unit flags are read by projection from the global address.
The evaluation may disclose the private data.

Here is a sufficient exact statement about an algorithm to
construct. Use Q80's fixed whole-product sign, common bank
generated from H,W and public coins, and worst-case summed
options M^(1-gamma) 2^o(n), some gamma>0. The bank may
also use A and all G_t. The algorithms use bounded poly(N)
time and are defined on every legal input. Give each its
own private data only.

* Fix **any** A and mark list E. Draw fresh independent
  G_t and independent uniform D-bit u,v. Draw E' by the
  capped rule of Section 3 with no forbidden squares,
  independently of all matrices and coefficients. Put

      W=H(u+v)+E+E'.

  Compare publishing (0,u,E) and (1,v,E') on these same
  public fields. Include both arguments, all matrices, W
  and public bank coins in the observation. Require gap
  beta negligible in N uniformly in A,E at the indicated
  enlarged sizes. Only the publisher's fresh coins are
  omitted. Both readings would be Hu+E. A guarantee for
  every fixed pair E,E' would suffice as well.
* For random A,G, uniform fresh Y, and the independent v,E'
  law above, set W=Y+Hv+E'. Let f_(H,m)(Y) be the mean
  sign on (1,v,E'), conditional on A,G,Y, averaging also
  the bank coins. Require

      E_(A,G,m) |E_Y f_(H,m)(Y) (-1)^Y_m| >= d.

There is no demand of correctness on (0,u,E), or on every
matrix. Requiring utility for (1,v,E') does not by itself
hide the choice of side. The two conditions together, not a
new assumption on an algebraic problem, are what is missing.

## 3. Generating masks with one point per square

Given a forbidden set F of square labels, start with those
squares occupied. Visit the B offsets in fixed order. At
each offset draw a fresh vector of C independent errors of
rate k^(-1/2). Delete hits on occupied squares; mark all
remaining hits occupied. If the occupied count before a draw
exceeds k/2, delete **all** proposed hits at that and later
offsets. Write E' for the surviving marks only. This rule
never puts two marks in one square, for any coins.

For fixed |F|<=k/4 the following comparison costs at most

    eta_* = B (eta1 + 2^(-k/2) + zeta),
    zeta = (4 exp(1) M / k^(3/2))^(k/4).                          (81.2)

Compare ((G_t : all t), Hv+E') with the same matrices and
an independent uniform table, conditional on any fixed A.
Here v is independent uniform and not disclosed. For the
cap before any draw to bind, at least k/4 of all M proposed
hits are needed. A union bound over subsets gives zeta,
negligible since M/k^(3/2)=M^(-1/4+o(1)).

Replace the offsets in **reverse order**. At the current
offset, the occupied set is determined by the earlier proposals
and F, all independent of the current matrix. The later
responses are already uniform, so do not need the marks of
this offset. Outside the cap event use the forced-coordinate
comparison of [the exact selector](binary-route/selector.md)
Section 1 on G_t, with at most k/2 forced zeros. The extra
first k0+k0^2 coefficients contribute a known translation,
as do any other fixed summands independent of the fresh
secret. The inactive G blocks contribute zero. This proves
(81.2). We use unconditional probabilities of cap events,
not a promise conditional on successful coverage. In particular
the claim can include any previously generated inputs and
noise lists independent of the fresh G_t, secret and proposals.
It can also include
other honest uses of all the matrices regenerated from supplied
public fields and independent coins. It does not give the
changed v or its error list to this observer.

## 4. One call of the cycle

Use Q75's (75.1) with four conditionally independent ordinary
streams D_i=A s_i+e_i, where s_i are uniform k0-bit strings,
with iid rate k0^(-1/2) errors. Every use of these streams
shares the same A, even at different links. Their law does
not use G. For the current four operands let

    Y=(D_1+D_2) D_3+D_4 = H w + E_base.

Use w=(s_4,(s_1+s_2) tensor s_3,0). E_base is the error
expansion of Q80 Section 2. It is determined without any
G_t and supported within the four error supports. Order its
points within each square. Place the j-th point of every
square in E_j for j=1,...,P; truncate after P for a total
algorithm. The probability of truncation is at most

    tau_0 = C (4 exp(1) B/(P sqrt(k0)))^P.

Here B/sqrt(k0)=M^(-7/60+o(1)), so the growing P gives
negligible loss. Forbid all the squares hit by E_base.
Use independent coefficient and proposal tapes for the P-1
mask streams of Section 3. After each mask additionally forbid
its hit squares in **all** later masks; the surviving supports
are therefore dependent. Use uniform D-bit coefficients
r_j and the resulting lists Z_j. Write

    T_j=H r_j+Z_j for j=1,...,P-1;    T_0=T_P=0.

The supports of the Z_j use disjoint squares, none occupied
by E_base. Thus

    Ebar_j = E_j + Z_(j-1) + Z_j

is **one** legal mark list, including on every cap branch.
Choose w_1,...,w_P uniformly subject to XOR w_j=w. Publish
one ordinary program of Section 2 per j on

    u_j=w_j+r_(j-1)+r_j,   Ebar_j,       r_0=r_P=0,

with fresh independent uniform W_j and bank coins per j,
shared across all I rows in that link. Return the product
of their signs (XOR of the corresponding sign bits).
All splitting and mask draws are local to the row and
the link. The sign conversion and parity use P times
constant overhead by Q80. The desired tables are

    Y_j=H w_j+E_j+T_(j-1)+T_j.                                   (81.3)

Their sum is Y on nontruncation. There is no requirement
that the real programs output these tables exactly.

## 5. Switch and simulation of the call

Program W_j=Y_j+Hv_j+E'_j independently using Section 3
with F empty; then change to (1,v_j,E'_j). The programming
step costs eta_*: make Y_j from known data using the supplied
public G_t. The new v_j,E'_j are not used in that change
except through the supplied masked table. For the subsequent
argument change their actual values can be used.

Here is why Section 2 suffices for the **whole** argument
change despite setup reuse. First sample A, underlying stream
seeds, all masks and all error schedules of this call. The
ordinary mark Ebar_j is determined without any G_t. At fixed
such data u_j is uniform, since P>=2. Given the comparison
sample, set w_j to its supplied u_j plus the two incident
mask coefficients. Draw the other w_i uniformly subject to
the remaining sum. Use the supplied v_j,E'_j, G_t, W_j,
public bank coins and response, and complete previously
changed fields from the actual Y_i. All other uses of A and
of the stream seeds are retained. The other rows can be
generated with the same supplied W_j and bank coins. The
pilot computations of Q80 use the supplied A,G as well.
Thus no comparison at a G chosen after seeing it, and
no comparison conditioned on a fixed split coefficient,
is needed. The bound beta applies by averaging the fixed
A,Ebar_j cases with the rest of the independent context.
The score and guard never choose which call is changed.

After all P switches, the row's masks occur only through
(81.3). Replace T_j by fresh uniform tables in **decreasing**
j. Earlier noise lists determine the forbidden set; later
masks, now uniform, need no such lists. For the forbidden
count before any one mask to exceed k/4, one of the four
original streams or the P-1 mask streams must have at least

    a = floor(k/(4(P+4)))

proposals. All the proposal rates are at most k0^(-1/2).
The probability is bounded by

    tau_1 = (P+4) (exp(1) M/(a sqrt(k0)))^a.

This is negligible since M/sqrt(k0)=M^(4/5+o(1)) whereas
a=M^(5/6+o(1)). Where the bound on F holds, use (81.2),
drawing all earlier masks with the challenge matrices, their
lists independently of those matrices. This is a fixed-index
telescope, not a switch at a selected interesting square.

The map from the P-1 uniform edge tables to the P shares
of a given sum is a bijection by successive XOR. Therefore
after charging tau_0 the changed invocation can be sampled
from Y alone, given A,G: choose a uniform split of Y, then
draw the marked seeds, W_j and publications as above. Its
complete one-sided cost is bounded by

    a_call = P (eta_* + beta) + (P-1)(eta_* + tau_1) + tau_0.

This calculation is for an actual row change with every
other row regenerated as in Q75. There is no assumption on
a public sampler of all the original masks conditional on Y.

## 6. Why weak readings survive the split

Let g_(H,m)(Y) be the mean signed product in this simulated
call. For fixed A,G, uniform Y and a uniform split of Y, the
P individual summands are independent uniform after averaging
over Y, not conditional on Y. Their marked draws are independent.
Hence

    E_Y g_(H,m)(Y) (-1)^Y_m
      = ( E_Y f_(H,m)(Y) (-1)^Y_m )^P.

Absolute values and Jensen now give average absolute mass
at least d^P=delta. This is why the logarithmic number of
shares is useful: even at d inverse polynomial in n,
log(1/delta)=O(log^2 n). A polynomial number of shares
would not give the same conclusion at that utility.

Take [Q80](quadratic-blocks.md) Sections 4-5 with (A,G)
in place of A and g in place of f. In its pilot use the
actual simulated split and fresh marked emissions. Replace
a_star there by

    8 F K a_call + (5 T V + 8 F K) eta0,

and use eta0 in the other base-stream changes. Each one
uses A from its own challenge, regenerating all G and
public computations. In particular active pilots are never
conditioned inputs to a decision comparison. After switching
an entire row to the split simulations, its private Q75
streams occur only through their target columns; after
replacement these columns couple by the same parity rule.
The independent trial score uses g, so signed weak gains
work without predicting their signs.

All budgets remain bounded poly(N). The P calls and their
supplementary whole-product tests cost only 2^o(n) factors
at the packed interface. Q80 gives the stated scalar saving
and the same whole-word handoff **conditional on Section 2**.
No new list of corrections is printed at the final gate
stage. This is a binary quadratic task on actual inputs of
the general compiler, not a proof from a restriction on the
sources' Toffoli counts.

**First missing step.** Generate the short programs for
(81.1) with comparable whole descriptions in Section 2.
In particular the proof of (81.2) is not such an issuer:
it replaces an unused masked table before any corresponding
private coefficients are needed. Giving those coefficients
to the same ordinary comparison would not be justified.
