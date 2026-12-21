# Deterministic Q146 bank: share noisy votes within each group

21 December 2026 at 146675c. [Checkpoint](rare-checkpoint.md),
[Q146](../rare-rows.md), [dirty selector](bundle-codebook.md).
**Unconditional proposer and sharp arbitrary-row scale. Does
not attain (146.1) for the promised class.**

## 1. Statement

Use the [December B](../plan.md) model, arbitrary fixed polynomial
source bound s, positive distinct-wire n-bit NOT/CNOT/Toffoli,
rightmost gate first, N=2^n. Use Q146 as written: for fixed
rational 0<lambda<=1/4 and fixed positive integer c let

    r=floor(n/128), J=2^r, h=61r, H=2^h, k=62r, l=63r,
    L=2^(60r), rho=(n+1)^(-c), tau=2^(-floor((1-lambda)r)).

Keep its fields, frame law, questions (Z,v), label v(D_u(Z))
and n-bit address (u,z). Construct separately for every
orientation, bit and frame. The method is deterministic
poly(N,s) from the table alone and supplies **actual words**
of length <=L. For every frame where rank loss is not charged,
at least

    Omega( L log(n) / rho^2 )

rows have signed correlation >=rho, even at **each** setting
of z when the mean is taken just over (Z,v). There is no
absolute-value cancellation to worry about. This works even
on arbitrary arrays of desired bits indexed by row and question.
In particular there is no independence requirement on the
desired labels, the rows or the frame columns after projection.
If frames with rank loss are charged as all bad, the fraction
lost is at most (J^62-1)(2^(129r-n)-1)/(J^129-1)=o(1).
Thus the mean good fraction is Omega(log(n)/(J rho^2)).
The required fraction is at least J^(-1+lambda), still higher
by an exponential factor. Below fixed startup sizes give a
constant answer. No complete comparison-B solution follows.

## 2. A bank with no new address inputs

Let w be the largest power of two <=(log2 n)/2. Set

    B=L w/128,   m=largest power of two <=1/(64 rho^2).

For large n, B and m are integers and B m<=H/2. Name B m
rows by (zeros,b,j), 0<=b<B, 0<=j<m. There is at least
one initial zero. These names are a choice of where to do
well, **not** an assumption about the incoming register.
Use one of these high wires as designated output. For every
question we may choose one sign s_b per group and one sign
e_j per position, shared across groups. On the named rows
the answer sign is

    s_b e_j.

Implement this by toggling the output by the bits of the two
tables (-1 is bit 1), with no test of the initial zeros.
On the other rows this is still a legal permutation; no
score is needed there. On the named rows the output starts
at zero. The same construction would work for an arbitrary
fixed choice of the high bits by adjusting the polarity.

To print the B-entry single-bit table use Section 2 of
[the selector construction](bundle-codebook.md) with address
width log2 B, one output bit (not its codebook decoder),
the same w and ceil(2 log2 n) low address bits. Its literal
cost is <=28 B/w+poly(n). It needs the address, the output,
at most log2 B+1 scan bits and 2^w dirty cells. There is room
even leaving the j bits alone: 2 log2 B+log2 m+2+2^w<n
eventually. All workspace is returned on every input. The
m-entry sign table uses a disjoint scan at poly(n) cost
including mixed controls and a borrow. Thus the total is
<=28 L/128+poly(n)<L. The initial address order can be
restored or the bit designated directly. There is no XOR
output convention needed here, unlike Q145.

## 3. Every named row can win

Process each of the Q=q^p(q-1) questions of Q146 once in
fixed order. Q is polynomial in N and exceeds any polynomial
in n eventually. Keep a weight on every named row, initially
one. For a fixed question denote the prescribed signs by
t_(b,j). Take independent fair temporary e_j and define

    s_b=sign(sum_j t_(b,j) e_j),     ties +1.

Within any one group the summands are independent fair
signs. Exchangeability and the identity after summing
over j give for **each** named row

    E g_(b,j) = E|S_m|/m >= 1/sqrt(3m) >= 4 rho,
    g_(b,j) = t_(b,j) s_b e_j,

where S_m is the sum of m fair signs. For the bound,
E S_m^2=m, E S_m^4=3m^2-2m and Holder gives
E S_m^2 <= (E|S_m|)^(2/3) (E S_m^4)^(1/3).
No independence between groups is used.

Fix the e_j one at a time maximizing the conditional
expected sum of weighted g. For a fixed row, condition on
its own remaining fair bit if not yet fixed; all the other
unfixed terms in the same group have a binomial sum.
This computes the conditional expectations exactly, including
ties, even though different groups use the same e_j. Fix
the s_b accordingly. The actual weighted average is >=4 rho.
Update weights by multiplying by 1-rho g. Total mass after
the bank is at most

    B m exp(-4 Q rho^2).

A row with sum g <= Q rho would have weight >=exp(-2 Q rho^2)
by ln(1-x)>=-x-x^2 for |x|<=1/2, impossible eventually
since ln(B m)<=n and Q rho^2 grows exponentially. All
weights and conditional expectations have polynomial bit
length in N, e.g. use common denominators (n+1)^(c Q)
and dyadic factors of at most m bits. This is a fixed bank
on the full uniform question set, not a resampling of the
questions proportional to a successful score. It uses no
source spelling. It is also immaterial that the required score
is defined separately per row, as the guarantee is simultaneous.

## 4. General compositional rule

One can replace the group table by a search over **any**
printable family on b. For the current question and weights
let

    d_b=sum_j w_(b,j) t_(b,j) e_j.

After choosing the signs e, the exact remaining objective
is sum_b d_b s_b. The table optimum is sum_b |d_b|. Select
e by the conditional expectations in Section 3, still
using **unweighted** group majorities in that computation.
The optimum at the chosen e is at least the weighted value
of these majorities. No conditional expectation of an
absolute sum with arbitrary weights has to be evaluated.
Suppose a word or formula selected by the signed prices d
achieves a fraction xi of that optimum at the available
price. Then the normalized one-step weighted gain is
>=xi/sqrt(3m). The same proof works when
m<=xi^2/(48 rho^2), provided the actual combined sign is
printed at price <=L. For example arbitrary current prices
can be sent into a deterministic signed search on b alone,
with the j table and the output bit kept separate. This
rule needs an **actual** signed correlation for this price;
a large unweighted agreement on a different group or a
claim that every previous row kept its gain is not enough.
It is a composition identity, not an unrestricted new
lower bound. It explains the square rather than first
power of the available inverse correlation in Section 1.

## 5. Scope and checks

[Counting calibration](rare-scale.md) proves the matching
order for unrestricted raw data on one frame, even retaining
the interpolation and form law. The unresolved step is a
gain on the promised class, not a change to that law.

Base 146675c with the experiment delta, standard library
Python 3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_rare_bank.py

[Script](check_rare_bank.py), [raw counts](rare-bank-results.json).
For m=1,2,4, all sign targets, fixed prefixes and positions
gave 2,046 agreements of the binomial conditional expectation
with direct enumeration, including ties. All 276 pairs of
groups passed simultaneous greedy fixing with successive
integer weights. The 15,625 pairs of triples on -2 through
2 passed the one-coordinate contraction inequality used in
the count. These checks do not test large literal synthesis,
the whole Q146 transfer or unrestricted discovery.
